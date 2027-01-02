// Storage layer. Today: the phone's localStorage.
// Later: same shape in Firestore (users/{uid}/exercises, workouts, sessions, settings),
// so only this file changes when we switch.
import { GUIDES } from "./guides.js";
import { SEED_VERSION, PROGRAM_VERSION, DB_SCALE, seedExercises, extraExercises, skatingWorkouts, skatingShort, recoveryWorkouts, homeWorkouts, morningWorkouts, seedWorkouts, seedSettings } from "./seed.js";

const KEY = "gymlog.v1";
const clone = (o) => JSON.parse(JSON.stringify(o));

// A new exercise from the seed; "start" becomes a typed baseline ("Start: 10 kg")
function newEx(e, id) {
  const { start, ...rest } = clone(e);
  const x = { ...rest, note: "", last: null };
  if (GUIDES[id]) x.cue = GUIDES[id].cue;
  if (start != null) x.last = baseline(x, start);
  if (start != null && x.type === "timed" && x.fixed && !x.noKg) x.last = { ...x.last, kg: start, sets: [], top: 30 }; // a carry: start is the weight, not the seconds
  return x;
}
const baseline = (ex, v) => ({ date: new Date().toISOString(), kg: ex.type === "timed" ? null : v, sets: [{ kg: ex.type === "timed" ? null : v, reps: ex.type === "timed" ? v : 0 }], top: ex.type === "timed" ? v : 0, baseline: true });

function fresh() {
  const exercises = {};
  for (const [id, e] of Object.entries({ ...seedExercises, ...extraExercises })) exercises[id] = newEx(e, id);
  return { seed: SEED_VERSION, program: PROGRAM_VERSION, guideRev: GUIDE_REV, nameRev: NAME_REV, exercises, workouts: clone(seedWorkouts), sessions: {}, settings: clone(seedSettings) };
}

// Exercises that turned out to be the same machine: [from, to]
const MERGES = [["seated_ham_curl", "ham_curl"]];

function mergeExercises(db) {
  for (const [from, to] of MERGES) {
    const a = db.exercises[from];
    if (!a) continue;
    const b = db.exercises[to];
    if (b) {
      if (a.last && (!b.last || (a.last.date || "") > (b.last.date || ""))) b.last = a.last; // keep the most recent result
      if (!b.note && a.note) b.note = a.note;
      if (!b.scale && a.scale) b.scale = a.scale;
    } else db.exercises[to] = a;
    delete db.exercises[from];
    for (const w of Object.values(db.workouts)) for (const it of w.items) if (it.ex === from) it.ex = to;
    for (const s of Object.values(db.sessions)) {
      if (s.entries && s.entries[from]) { s.entries[to] = s.entries[to] || s.entries[from]; delete s.entries[from]; }
    }
  }
}

// Program v2 (2026-11-19): the free-weight program replaces workouts A-D once.
// Exercises that already exist keep their results, note, step and scale; only name, type, cue and the
// new fields (per, repUnit, rest, fixed...) are taken from the seed. The old A-D are kept in db.archive.
// Bump when guides.js cues change and should replace the saved one-line cues (once)
const GUIDE_REV = 1;
const REST_REV = 1; // 1: program exercises get the rest times from the PT how-tos; dumbbell exercises get the dumbbell rack scale (only where nothing is set)
const PROG_REV = 6; // 4: skating doc revision 2026-11-24 (intervals ladder level 1 first in S2, straight-arm pulldown + Z2 20 min in S4)
// 3 was: // 3: Hammer Curl named "DB Hammer Curl" (user had renamed it to Cable by mistake)
// 2 was: // 2: PT review 2026-11-23: deadlift 3 sets, farmer's carry 40-50 m, Glute Press merged into the old glute_bridge entry (keeps its 46 kg history), shorter leg-curl cue
// 1: Low B uses the Prone Cable Leg Curl instead of the machine Leg Curl (2026-11-23)
const NAME_REV = 2; // 2: also older built-in exercises (chest press, leg press …) in Title Case // 1: exercise names in Title Case (seed exercises only; custom ones untouched)
const PATCH = ["name", "type", "cue", "per", "repUnit", "repStep", "rest", "fixed", "wstep"];
function applyProgram(db) {
  if ((db.program || 1) >= PROGRAM_VERSION) return;
  for (const [id, seed] of Object.entries(seedExercises)) {
    const ex = db.exercises[id];
    if (!ex) continue;
    for (const k of PATCH) { if (k in seed) ex[k] = seed[k]; else delete ex[k]; }
    if (!ex.last && seed.start != null) ex.last = baseline(ex, seed.start);
  }
  db.archive = db.archive || {};
  db.archive.program1 = { savedAt: new Date().toISOString(), workouts: db.workouts };
  db.workouts = clone(seedWorkouts);
  db.program = PROGRAM_VERSION;
}

// Bring older saved data up to date: add exercises/scales that the seed has and the saved data lacks
// Programs (0.14.0): db.programs = { <id>: { name, code, workouts: {A..D}, deleted? } }, db.activeProgram.
// db.workouts always points at the active program's workouts (same object), so the rest of the app needs no change.
const linkActive = (db) => { if (db.programs && db.programs[db.activeProgram]) db.workouts = db.programs[db.activeProgram].workouts; };

function migrate(db) {
  linkActive(db);
  mergeExercises(db);
  applyProgram(db);
  for (const [id, e] of Object.entries({ ...seedExercises, ...extraExercises })) {
    if (!db.exercises[id]) db.exercises[id] = newEx(e, id);
    else if (e.scale && !("scale" in db.exercises[id])) db.exercises[id].scale = clone(e.scale);
    else if (e.scale && db.exercises[id].scale && db.exercises[id].scale.unit !== e.scale.unit
      && JSON.stringify(db.exercises[id].scale.values) === JSON.stringify(e.scale.values)) db.exercises[id].scale.unit = e.scale.unit; // unit corrected (lb -> kg), values untouched
  }
  if ((db.guideRev || 0) < GUIDE_REV) {
    for (const [id, g] of Object.entries(GUIDES)) if (db.exercises[id]) db.exercises[id].cue = g.cue;
    db.guideRev = GUIDE_REV;
  }
  if ((db.nameRev || 0) < NAME_REV) {
    for (const [id, e] of Object.entries({ ...seedExercises, ...extraExercises })) if (db.exercises[id]) db.exercises[id].name = e.name;
    const tc = (n) => n.replace(/[A-Za-z][A-Za-z']*/g, (w) => (w.length > 1 && w === w.toUpperCase() ? w : w[0].toUpperCase() + w.slice(1)));
    for (const [id, x] of Object.entries(db.exercises)) if (!x.custom && !seedExercises[id] && !extraExercises[id]) x.name = tc(x.name);
    db.nameRev = NAME_REV;
  }
  for (const [id, e] of Object.entries({ ...seedExercises, ...extraExercises })) if (e.handKg && db.exercises[id]) db.exercises[id].handKg = true;
  if ((db.restRev || 0) < REST_REV) {
    for (const [id, e] of Object.entries({ ...seedExercises, ...extraExercises })) {
      const x = db.exercises[id]; if (!x) continue;
      if (e.rest && !x.rest) x.rest = e.rest;
      if (e.scale === DB_SCALE && !(x.scale && x.scale.values && x.scale.values.length)) x.scale = clone(DB_SCALE);
    }
    if (db.settings.prepSec == null) db.settings.prepSec = 10;
    db.restRev = REST_REV;
  }
  if ((db.progRev || 0) < 1) {
    const d = db.workouts && db.workouts.D;
    if (d) d.items = d.items.map((i) => (i.ex === "ham_curl" ? { ex: "prone_leg_curl", sets: 3, min: 12, max: 15 } : i));
    db.progRev = 1;
  }
  if ((db.progRev || 0) < 2) {
    const d = db.workouts && db.workouts.D;
    if (d) d.items = d.items.map((i) => i.ex === "deadlift" && i.sets === 2 ? { ...i, sets: 3 } : i.ex === "farmers_carry" && i.min === 30 && i.max === 30 ? { ...i, min: 40, max: 50 } : i);
    const pc = db.exercises.prone_leg_curl;
    if (pc && /Start light, about 10 kg/.test(pc.cue || "")) pc.cue = seedExercises.prone_leg_curl.cue;
    const gp = db.exercises.glute_press, gb = db.exercises.glute_bridge;
    const usedGp = Object.values(db.sessions).some((x) => x.entries.glute_press) || Object.values(db.workouts).some((w) => w.items.some((it) => it.ex === "glute_press"));
    if (gb && gp && !gp.last && !usedGp) {
      gb.type = "weight"; gb.name = gp.name; gb.cue = gp.cue; gb.rest = gb.rest || gp.rest;
      delete db.exercises.glute_press;
    } else if (gp && !gb) { db.exercises.glute_bridge = gp; delete db.exercises.glute_press; }
    db.progRev = 2;
  }
  if ((db.progRev || 0) < 3) {
    const hc = db.exercises.hammer_curl;
    if (hc && /^(Cable )?Hammer Curl$/i.test(hc.name)) hc.name = "DB Hammer Curl";
    db.progRev = 3;
  }
  if (!db.programs) {
    db.programs = { fw4: { name: "4-Day Free Weight", code: "FW4", workouts: db.workouts } };
    const old = db.archive && db.archive.program1;
    if (old && old.workouts) db.programs.mx4 = { name: "Machines (old)", code: "MX4", workouts: clone(old.workouts) };
    db.activeProgram = "fw4";
    for (const s of Object.values(db.sessions)) if (!s.program) s.program = old && old.savedAt && s.startedAt < old.savedAt ? "mx4" : "fw4";
  }
  if (!db.programs.rc4 && !db.recoveryAdded) { db.programs.rc4 = { name: "Recovery (rest days)", code: "RC4", light: true, workouts: clone(recoveryWorkouts) }; db.recoveryAdded = true; }
  if (!db.programs.sk4 && !db.skatingAdded) { db.programs.sk4 = { name: "Skating (pre-season)", code: "SK4", workouts: clone(skatingWorkouts) }; for (const l of Object.keys(skatingShort)) db.programs.sk4.workouts[l].short = clone(skatingShort[l]); db.skatingAdded = true; }
  if (!db.programs[db.activeProgram]) db.activeProgram = Object.keys(db.programs)[0];
  // Before 2026-11-25 SK4 ran S1 Low A, S2 Up A, S3 Low B, S4 Up B as A-D; migrations 4-6 were written for that order
  const skOld = !!(db.programs.sk4 && db.programs.sk4.workouts.A && /^S1 Low A/.test(db.programs.sk4.workouts.A.name));
  if ((db.progRev || 0) < 4 && skOld) {
    const w = db.programs.sk4.workouts;
    w.B = clone(skatingWorkouts.A); w.B.name = "S2 Up A - Intervals + Push";
    const d = w.D.items;
    if (!d.some((i) => i.ex === "straight_arm_pulldown")) { const k = d.findIndex((i) => i.ex === "reverse_fly"); d.splice(k + 1, 0, { ex: "straight_arm_pulldown", sets: 2, min: 12, max: 15 }); }
    d.forEach((i) => { if (i.ex === "cardio_z2" && i.min === 1800) { i.min = 1200; i.max = 1200; } });
    const c = db.exercises.cardio_4x4;
    if (c && /^Cardio Intervals 4x4/.test(c.name)) { c.name = "Cardio Intervals (SkiErg/Rower)"; c.rest = 120; c.cue = GUIDES.cardio_4x4.cue; }
    const z = db.exercises.cardio_z2; if (z) z.cue = GUIDES.cardio_z2.cue;
  }
  if ((db.progRev || 0) < 5 && skOld) {
    // 5: skating doc 2026-11-25: S1 leg curl is the Stability Ball Leg Curl (2 × 10-12)
    for (const it of db.programs.sk4.workouts.A.items) if (it.ex === "prone_leg_curl") Object.assign(it, { ex: "ball_leg_curl", sets: 2, min: 10, max: 12 });
  }
  if ((db.progRev || 0) < 6 && skOld) {
    // 6: short versions from the skating doc; the intervals keep the ladder level set in the full S2
    const w = db.programs.sk4.workouts;
    for (const l of ["A", "B", "C", "D"]) if (w[l] && !(w[l].short && w[l].short.length)) w[l].short = clone(skatingShort[{ A: "B", B: "A", C: "D", D: "C" }[l]]);
    const full = w.B.items.find((i) => i.ex === "cardio_4x4"), sh = w.B.short.find((i) => i.ex === "cardio_4x4");
    if (full && sh) Object.assign(sh, { sets: full.sets, min: full.min, max: full.max });
  }
  if ((db.progRev || 0) < 7 && skOld) {
    // 7: skating doc 2026-11-25 renumbered the sessions to the training order: new S1 = old S2 (Up A), S2 = old S1 (Low A),
    // S3 = old S4 (Up B), S4 = old S3 (Low B). Move the workouts (keeping any edits) and the logged sessions' letters.
    const w = db.programs.sk4.workouts, o = { ...w }, MAP = { A: "B", B: "A", C: "D", D: "C" };
    for (const l of ["A", "B", "C", "D"]) { w[l] = o[MAP[l]]; if (/^S\d /.test(w[l].name)) w[l].name = skatingWorkouts[l].name; }
    for (const s of Object.values(db.sessions || {})) if (s.program === "sk4" && MAP[s.workout]) s.workout = MAP[s.workout];
  }
  if ((db.progRev || 0) < 8 && db.programs && db.programs.sk4) {
    // 8 (2026-11-27): the user's second Z2 round (rower) was logged under Cardio Intervals as 1 x 4:30 + five 1 s filler sets
    // because Z2 couldn't be added twice. Move it to its own "Steady Cardio Z2 (2)" row and restore the intervals' "last".
    const s = (db.sessions || {})["2026-11-27T09:13:18.989Z"], iv = s && s.entries && s.entries.cardio_4x4;
    if (s && iv && iv.sets.length === 6 && iv.sets[0].reps === 270 && iv.sets.slice(1).every((x) => x.reps === 1) && db.exercises.cardio_z2 && db.exercises.cardio_4x4) {
      const z = db.exercises.cardio_z2, id = "cardio_z2#2";
      db.exercises[id] = { ...clone(z), name: z.name + " (2)", alias: "cardio_z2", last: null };
      s.entries[id] = { ...iv, sets: [iv.sets[0]], machine: { ...(iv.machine || {}), pace: "2:25" } };
      delete s.entries.cardio_4x4;
      s.extra = (s.extra || []).filter((i) => i.ex !== "cardio_4x4"); s.extra.push({ ex: id, sets: 1, min: 1200, max: 1200, today: true });
      const prev = Object.values(db.sessions).filter((x) => x !== s && x.entries && x.entries.cardio_4x4 && x.entries.cardio_4x4.sets.length).sort((a, b) => (a.startedAt < b.startedAt ? 1 : -1))[0];
      if (prev) { const ps = prev.entries.cardio_4x4.sets; db.exercises.cardio_4x4.last = { date: prev.finishedAt || prev.startedAt, kg: null, sets: ps.map((x) => ({ kg: x.kg, reps: x.reps })), top: Math.max(...ps.map((x) => x.reps)) }; }
    }
  }
  if (db.programs && db.programs.sk4) db.progRev = Math.max(db.progRev || 0, 8);
  if ((db.progRev || 0) < 9 && db.programs && db.programs.sk4) {
    // 9 (skating doc 2026-11-25/29): S1 pull-ups 4 -> 3 sets + Pull-Up Negative (1 x 2-3); Low Walk is counted in steps, not metres
    const a = db.programs.sk4.workouts.A, pu = a && a.items.find((i) => i.ex === "pull_up");
    if (pu && pu.sets === 4) pu.sets = 3;
    if (a && pu && !a.items.some((i) => i.ex === "pull_up_negative")) a.items.splice(a.items.indexOf(pu) + 1, 0, { ex: "pull_up_negative", sets: 1, min: 2, max: 3 });
    if (db.exercises.low_walk && db.exercises.low_walk.repUnit === "m") db.exercises.low_walk.repUnit = "steps";
  }
  if ((db.progRev || 0) < 10 && db.programs && db.programs.sk4) {
    // 10 (skating doc 2026-11-29): BB Hip Thrust is back in S2 (B) as exercise 6, 3 x 10-12, before the optional Z2
    const b = db.programs.sk4.workouts.B;
    if (b && db.exercises.hip_thrust && !b.items.some((i) => i.ex === "hip_thrust")) {
      const z = b.items.findIndex((i) => i.ex === "cardio_z2");
      b.items.splice(z < 0 ? b.items.length : z, 0, { ex: "hip_thrust", sets: 3, min: 10, max: 12 });
    }
  }
  if (db.programs && db.programs.sk4) db.progRev = Math.max(db.progRev || 0, 10);
  if ((db.progRev || 0) < 11) {
    // 11 (2026-11-30): weight/bodyweight exercises per leg/side log left + right separately. Programs count entries, so planned sets double.
    // Not for: Cable Lateral Raise (superset), the three mobility drills and the three bodyweight strength moves.
    for (const id of ["cable_lateral", "band_ext_rotation", "thoracic_rotation", "ankle_mobility", "skater_bound", "slider_lateral_push", "lateral_step_up"]) if (db.exercises[id]) db.exercises[id].sides = false;
    const dbl = (it) => { const e = db.exercises[it.ex]; if (e && e.type !== "timed" && !e.alias && (e.per === "leg" || e.per === "side") && e.sides !== false) it.sets *= 2; };
    for (const p of Object.values(db.programs || {})) for (const w of Object.values(p.workouts)) { (w.items || []).forEach(dbl); (w.short || []).forEach(dbl); }
    for (const x of Object.values(db.sessions || {})) if (!x.finishedAt) (x.extra || []).forEach(dbl);
    db.progRev = Math.max(db.progRev || 0, 11);
  }
  if ((db.progRev || 0) < 12) {
    // 12 (2026-11-30): Bird Dog in SK4 S2 after the Copenhagen plank; new program HM2 "Home mobility" (two workouts, own between-exercise rest 10 s); RC4 between-exercise rest 30 s
    const sk = db.programs.sk4;
    if (sk && sk.workouts.B) {
      const add = (list, sets) => { if (!list || list.some((i) => i.ex === "bird_dog")) return; const k = list.findIndex((i) => i.ex === "copenhagen_short"); list.splice(k < 0 ? 0 : k + 1, 0, { ex: "bird_dog", sets, min: 6, max: 6 }); };
      add(sk.workouts.B.items, 2); add(sk.workouts.B.short, 1);
    }
    if (!db.programs.hm2) db.programs.hm2 = { name: "Home mobility", code: "HM2", restBetween: 10, workouts: clone(homeWorkouts) };
    if (db.programs.rc4 && db.programs.rc4.restBetween == null) db.programs.rc4.restBetween = 30;
    db.progRev = Math.max(db.progRev || 0, 12);
  }
  if ((db.progRev || 0) < 13) {
    // 13 (2026-11-30): no warm-up row in HM2 (stretching sessions)
    if (db.programs.hm2) db.programs.hm2.noWarmup = true;
    db.progRev = Math.max(db.progRev || 0, 13);
  }
  if ((db.progRev || 0) < 14) {
    // 14 (2026-12-03): baseline body weight 64.4 kg of 2 Dec, from the skating chat's tracker (the user will enter later ones in Settings)
    db.bodyLog = db.bodyLog || [];
    if (!db.bodyLog.some((b) => b.date === "2026-12-02")) db.bodyLog.push({ date: "2026-12-02", kg: 64.4 });
    db.bodyLog.sort((x, y) => x.date.localeCompare(y.date));
    db.progRev = Math.max(db.progRev || 0, 14);
  }
  if ((db.progRev || 0) < 15) {
    // 15 (2026-12-05, skating chat): full set counts from week 2 (only where still the week-1 value),
    // S3 Z2 25 min, and the third Single-Leg RDL set per leg of 5 Dec that the app had no room for
    const sk = db.programs.sk4;
    const bump = (L, id, from, to, key = "sets") => {
      const it = sk && sk.workouts[L] && sk.workouts[L].items.find((x) => x.ex === id);
      if (it && it[key] === from) { it[key] = to; if (key === "min") it.max = to; }
    };
    bump("D", "skater_bound", 2, 3); bump("D", "slider_lateral_push", 2, 3); bump("D", "low_walk", 2, 3);
    bump("D", "db_sl_rdl", 4, 6); bump("C", "cardio_z2", 1200, 1500, "min");
    const ss = db.sessions["2026-12-05T08:26:36.175Z"], e = ss && ss.entries.db_sl_rdl;
    if (e && e.sets.length === 4 && e.sets.every((x) => x.kg === 6 && x.reps === 8)) {
      e.sets.push({ kg: 6, reps: 8, side: "L" }, { kg: 6, reps: 8, side: "R" });
      const last = db.exercises.db_sl_rdl && db.exercises.db_sl_rdl.last;
      if (last && last.date === ss.finishedAt && last.sets.length === 4) last.sets.push({ kg: 6, reps: 8 }, { kg: 6, reps: 8 });
    }
    db.progRev = Math.max(db.progRev || 0, 15);
  }
  if ((db.progRev || 0) < 16) {
    // 16 (2026-12-05, skating chat item 8): Copenhagen (Short Lever) hold 15 -> 20 s (PT target; a fixed hold has one goal),
    // S3 Z2 follows the weekly table: 30 min from 7 Dec, 35 from 14 Dec, 20 from 21 Dec (week 5)
    const sk = db.programs.sk4;
    if (sk) {
      for (const w of [sk.workouts.B]) for (const it of [...(w.items || []), ...(w.short || [])])
        if (it.ex === "copenhagen_short" && it.min === 15) { it.min = 20; it.max = 20; }
      const z = sk.workouts.C && sk.workouts.C.items.find((x) => x.ex === "cardio_z2");
      if (z) z.dated = [["2026-12-07", 1800], ["2026-12-14", 2100], ["2026-12-21", 1200]];
    }
    db.progRev = Math.max(db.progRev || 0, 16);
  }
  if ((db.progRev || 0) < 17) {
    // 17 (2026-12-15, skating chat item 12): the 15 Dec S3 Z2 lost its timer (logged 585 s, ridden about 37 min on the bike);
    // only if still 585 (the user may have fixed it by hand). Week 5 (21–27 Dec) runs the Short versions of SK4.
    const ss = db.sessions["2026-12-15T13:07:02.875Z"], e = ss && ss.entries.cardio_z2;
    if (e && e.sets.length === 1 && e.sets[0].reps === 585) {
      e.sets[0].reps = 2220;
      const last = db.exercises.cardio_z2 && db.exercises.cardio_z2.last;
      if (last && last.sets && last.sets.length === 1 && last.sets[0].reps === 585) { last.sets[0].reps = 2220; last.top = 2220; }
    }
    if (db.programs.sk4 && !db.programs.sk4.shortDates) db.programs.sk4.shortDates = [["2026-12-21", "2026-12-27"]];
    db.progRev = Math.max(db.progRev || 0, 17);
  }
  if ((db.progRev || 0) < 18) {
    // 18 (2026-12-22, audit): "Last:" kept no left/right; take the sides back from the session it came from.
    // Also drop program lines whose exercise no longer exists (deleting a custom one only cleaned the active program)
    for (const [id, e] of Object.entries(db.exercises)) {
      const l = e.last; if (!l || l.baseline || !l.sets || l.sets.some((x) => x.side)) continue;
      const s = Object.values(db.sessions || {}).find((x) => x.finishedAt === l.date), en = s && s.entries[id];
      if (en && en.sets.length === l.sets.length) l.sets.forEach((x, i) => { if (en.sets[i].side) x.side = en.sets[i].side; });
    }
    const known = (i) => !!db.exercises[i.ex];
    for (const p of Object.values(db.programs || {})) for (const w of Object.values(p.workouts || {})) {
      w.items = w.items.filter(known); if (w.short) w.short = w.short.filter(known);
    }
    db.progRev = Math.max(db.progRev || 0, 18);
  }
  if ((db.progRev || 0) < 19) {
    // 19 (2026-12-25, skating chat): the ball leg curl cue contradicted itself (hips are up, only the shoulders stay down)
    const b = db.exercises.ball_leg_curl;
    if (b && b.cue) b.cue = b.cue.replace("Back stays on the floor.", "Shoulders stay on the floor.");
    db.progRev = Math.max(db.progRev || 0, 19);
  }
  if ((db.progRev || 0) < 20) {
    // 20 (2026-12-26, skating chat): the glute press machine is done one leg at a time; logged left + right, so planned entries double. History stays.
    const g = db.exercises.glute_bridge;
    if (g && !g.per) {
      g.per = "leg"; g.cue = GUIDES.glute_bridge.cue;
      const dbl = (i) => { if (i.ex === "glute_bridge") i.sets *= 2; };
      for (const p of Object.values(db.programs || {})) for (const w of Object.values(p.workouts || {})) { (w.items || []).forEach(dbl); (w.short || []).forEach(dbl); }
      for (const x of Object.values(db.sessions || {})) if (!x.finishedAt) (x.extra || []).forEach(dbl);
    }
    db.progRev = Math.max(db.progRev || 0, 20);
  }
  if ((db.progRev || 0) < 21) {
    // 21 (2026-12-28, skating chat 27 Dec): the Copenhagen plank was the Long Lever all along: logged sets, "Last" and SK4 S2 move over.
    // Block 2: S3 Z2 dates, lighter week 25-31 Jan, DB Bench 10-12, pull-ups 3-4; Pallof press with both hands.
    const X = db.exercises, S = "copenhagen_short", G = "copenhagen_long", sk = db.programs.sk4;
    if (X[S] && X[G]) {
      for (const x of Object.values(db.sessions || {})) if (x.entries && x.entries[S] && !x.entries[G])
        x.entries = Object.fromEntries(Object.entries(x.entries).map(([k, v]) => [k === S ? G : k, v]));
      if (X[S].last && !X[G].last) { X[G].last = X[S].last; X[S].last = null; }
      if (sk && sk.workouts.B) for (const l of [sk.workouts.B.items, sk.workouts.B.short]) if (l && !l.some((i) => i.ex === G))
        for (const i of l) if (i.ex === S) { i.ex = G; i.min = i.max = 20; }
    }
    if (sk) {
      if (sk.workouts.A) for (const i of [...(sk.workouts.A.items || []), ...(sk.workouts.A.short || [])]) {
        if (i.ex === "db_bench" && i.min === 8 && i.max === 10) { i.min = 10; i.max = 12; }
        if (i.ex === "pull_up" && i.min === 3 && i.max === 3) i.max = 4;
      }
      const z = sk.workouts.C && sk.workouts.C.items.find((i) => i.ex === "cardio_z2");
      if (z) z.dated = [["2026-12-21", 1200], ["2026-12-28", 1800], ["2027-01-04", 2100], ["2027-01-11", 2400], ["2027-01-18", 2700], ["2027-01-25", 1200]];
      sk.shortDates = [["2026-12-21", "2026-12-27"], ["2027-01-25", "2027-01-31"]];
    }
    if (X.pallof_press) X.pallof_press.cue = GUIDES.pallof_press.cue;
    db.progRev = Math.max(db.progRev || 0, 21);
  }
  if ((db.progRev || 0) < 22) {
    // 22 (2026-12-28, skating chat): Trap Bar Deadlift replaces BB Deadlift in SK4 S2 (BB keeps its history); new Copenhagen Long Lever cue
    const w = db.programs.sk4 && db.programs.sk4.workouts.B;
    if (w && db.exercises.trap_bar_deadlift) for (const l of [w.items, w.short]) if (l && !l.some((i) => i.ex === "trap_bar_deadlift"))
      for (const i of l) if (i.ex === "deadlift") i.ex = "trap_bar_deadlift";
    if (db.exercises.copenhagen_long) db.exercises.copenhagen_long.cue = GUIDES.copenhagen_long.cue;
    db.progRev = Math.max(db.progRev || 0, 22);
  }
  if ((db.progRev || 0) < 23) {
    // 23 (2027-01-01, skating chat): program MF1 "Morning Flow"; replaced the same morning by 24
    db.progRev = Math.max(db.progRev || 0, 23);
  }
  if ((db.progRev || 0) < 24) {
    // 24 (2027-01-01, user): Morning Flow is workout C of HM2 "Home mobility", not a program of its own. Times changed
    // by hand and sessions already logged in MF1 (0.42.0) move along
    const mf = db.programs.mf1, hm = db.programs.hm2;
    if (hm && !hm.workouts.C) {
      hm.workouts.C = clone(morningWorkouts.C);
      if (mf && mf.workouts.A) { Object.assign(hm.workouts.C, clone(mf.workouts.A), { flow: true }); for (const k of ["prepSec", "sound", "lastShort"]) if (mf[k] != null) hm.workouts.C[k] = mf[k]; }
    }
    if (mf && hm) {
      for (const s of Object.values(db.sessions)) if (s.program === "mf1") { s.program = "hm2"; s.workout = "C"; }
      if (db.activeProgram === "mf1") db.activeProgram = "hm2";
      delete db.programs.mf1;
    }
    db.progRev = Math.max(db.progRev || 0, 24);
  }
  if ((db.progRev || 0) < 25) {
    // 25 (2027-01-02, skating chat): new pulling texts; Scapular Pull-Up in SK4 S1 before the pull-ups (full version only);
    // the two stroller walks of 29 Dec are light days
    for (const id of ["pull_up", "one_arm_row", "face_pull"]) if (db.exercises[id]) db.exercises[id].cue = GUIDES[id].cue;
    const a = db.programs.sk4 && db.programs.sk4.workouts.A, i = a ? a.items.findIndex((x) => x.ex === "pull_up") : -1;
    if (i >= 0 && !a.items.some((x) => x.ex === "scap_pull_up")) a.items.splice(i, 0, { ex: "scap_pull_up", sets: 1, min: 5, max: 6 });
    for (const s of Object.values(db.sessions)) if (s.free && s.light == null && s.name === "stroller" && (s.startedAt || "").startsWith("2026-12-29")) s.light = true;
    db.progRev = Math.max(db.progRev || 0, 25);
  }
  linkActive(db);
  return db;
}

export function load() {
  try {
    const raw = localStorage.getItem(KEY);
    if (raw) { const db = migrate(JSON.parse(raw)); save(db); return db; }
  } catch (e) {
    console.warn("load failed", e);
    // Never lose data to a bug: keep the unreadable copy before starting fresh
    try { const raw = localStorage.getItem(KEY); if (raw) localStorage.setItem(KEY + ".broken-" + Date.now(), raw); } catch (_) {}
  }
  const db = fresh();
  migrate(db);
  save(db);
  return db;
}

export function save(db) {
  try { localStorage.setItem(KEY, JSON.stringify(db)); }
  catch (e) { alert("Could not save on this device: " + e.message); }
}

export function exportJson(db) {
  return JSON.stringify(db, null, 2);
}

// Merge two copies of the data (e.g. the repo's and this phone's): every session from both, and for each exercise
// the newer real result. Names, notes, settings, rest, scales and programs come from `base` (the fuller history);
// anything only `extra` has is added. Returns migrated data.
export function mergeData(base, extra) {
  const m = migrate(clone(base)), x = migrate(clone(extra));
  for (const [id, s] of Object.entries(x.sessions)) if (!m.sessions[id]) m.sessions[id] = s;
  for (const [id, e] of Object.entries(x.exercises)) {
    const b = m.exercises[id];
    if (!b) { m.exercises[id] = e; continue; }
    const real = (l) => l && !l.baseline && l.date;
    if (real(e.last) && (!real(b.last) || e.last.date > b.last.date)) b.last = e.last;
  }
  for (const [id, p] of Object.entries(x.programs || {})) if (!m.programs[id]) m.programs[id] = p;
  if (Object.keys(x.sessions).length && x.activeProgram && m.programs[x.activeProgram]) m.activeProgram = x.activeProgram;
  return migrate(m);
}

// Finished sessions in `remote` that `local` doesn't have (sync refuses to overwrite those)
export const missingSessions = (local, remote) => Object.values(remote.sessions || {}).filter((s) => s.finishedAt && !(local.sessions || {})[s.id]);

export function importJson(text) {
  const db = JSON.parse(text);
  if (!db.exercises || !db.workouts || !db.sessions) throw new Error("Not a GymLog backup");
  migrate(db);
  save(db);
  return db;
}
