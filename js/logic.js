import { CATS } from "./alts.js";
// Theme-independent logic: targets, rotation, sessions.
export const LETTERS = ["A", "B", "C", "D"];

const round = (n) => Math.round(n * 100) / 100;
export const unitOf = (ex) => (ex.scale && ex.scale.unit) || "kg";

// Next/previous selectable weight: walks the machine's scale if it has one, else a fixed step
export function stepWeight(ex, cur, dir) {
  cur = cur || 0;
  const v = ex.scale && ex.scale.values;
  if (v && v.length) {
    if (dir > 0) { const n = v.find((x) => x > cur + 1e-9); return n === undefined ? v[v.length - 1] : n; }
    const p = [...v].reverse().find((x) => x < cur - 1e-9);
    return p === undefined ? 0 : p;
  }
  return Math.max(0, round(cur + dir * (ex.type === "timed" ? ex.wstep || 2.5 : ex.step)));
}

export const restFor = (db, ex) => ex.rest || db.settings.restSec;
export const repStepOf = (ex) => (ex.type === "timed" ? ex.step : ex.repStep || 1);
export const repCap = (ex) => (ex.type === "timed" ? "SECONDS" : ex.repUnit === "m" ? "METRES" : ex.repUnit ? ex.repUnit.toUpperCase() : "REPS");
const PER = { hand: "per hand", side: "per side", leg: "per leg", direction: "per direction" };
// Weight per hand: dumbbell in each hand (per "hand", or handKg on per-leg exercises like split squats)
// Timed per-leg/per-side holds log one entry per side; a "set" for the person is left + right together
// (per direction: all four). grp = entries per set.
// Weight/bodyweight exercises per leg/side log left and right separately (ex.sides === false turns it off); entries carry side "L"/"R"
export const splitSides = (ex) => !!ex && ex.type !== "timed" && !ex.alias && (ex.per === "leg" || ex.per === "side") && ex.sides !== false;
export const grp = (ex) => !ex ? 1 : ex.type !== "timed" ? (splitSides(ex) ? 2 : 1) : ex.per === "direction" ? 4 : ex.per === "leg" || ex.per === "side" ? 2 : 1;
export const setNoOf = (ex, n) => Math.ceil(n / grp(ex));
export const setsOf = (ex, item) => Math.ceil(item.sets / grp(ex));
export const perHand = (ex) => ex.per === "hand" || !!ex.handKg;
export const perText = (ex) => (ex.handKg && ex.per && ex.per !== "hand" ? `weight per hand, reps ${PER[ex.per]}` : PER[ex.per] || "");
// "8–10", "30 m", "8–10/leg": the rep range of one item
export function rangeText(ex, item, short = false) {
  const r = item.min === item.max ? `${item.min}` : `${item.min}–${item.max}`;
  const u = ex.repUnit ? " " + ex.repUnit : "";
  const per = ex.per === "leg" || ex.per === "side" ? (short ? "/" + ex.per : " " + PER[ex.per]) : "";
  return r + u + per;
}

export const fmtKg = (n) => (n == null ? "–" : String(round(n)).replace(/\.0+$/, ""));

export function openSession(db) {
  return Object.values(db.sessions).find((s) => !s.finishedAt) || null;
}

// Finished sessions of the active program (all programs with all = true)
export function finishedSessions(db, all = false) {
  return Object.values(db.sessions).filter((s) => s.finishedAt && (all || !db.activeProgram || (s.program || db.activeProgram) === db.activeProgram)).sort((a, b) => a.finishedAt.localeCompare(b.finishedAt));
}

// Next workout in A→B→C→D rotation after the last finished one
// A program may have fewer than four workouts (HM2 has A and B)
export const lettersOf = (db) => LETTERS.filter((l) => db.workouts && db.workouts[l]);
export const restBetween = (db) => { const p = db.programs && db.programs[db.activeProgram]; return p && p.restBetween != null ? p.restBetween : db.settings.restSec; };
// Letters that take turns. A flow workout (Morning Flow) is done any day and never moves the order of the others
const roundOf = (db) => { const ls = lettersOf(db), r = ls.filter((l) => !db.workouts[l].flow); return r.length ? r : ls; };
export function nextLetter(db) {
  const ls = roundOf(db), done = finishedSessions(db).filter((s) => ls.includes(s.workout));
  if (!done.length) return ls[0] || "A";
  const i = ls.indexOf(done[done.length - 1].workout);
  return ls[(i + 1) % ls.length] || ls[0] || "A";
}

// Which letters are done in the current round: a round ends when all four are done, then all start unmarked again
export function cycleDone(db) {
  let out = new Set();
  const ls = roundOf(db), all = finishedSessions(db);
  for (const s of all) { if (!ls.includes(s.workout)) continue; out.add(s.workout); if (out.size >= ls.length) out = new Set(); }
  for (const s of all) if (!ls.includes(s.workout) && db.workouts[s.workout] && new Date(s.finishedAt).toDateString() === new Date().toDateString()) out.add(s.workout); // flow: marked as done for today
  return out;
}

export const programOf = (db, s) => (db.programs && db.programs[s.program || db.activeProgram]) || null;
export function sessionCount(db) { return finishedSessions(db).length; }
export function sessionCountFor(db, letter) { return finishedSessions(db).filter((x) => x.workout === letter).length; }

// Today's target for one program item, from the exercise's last result
export function target(db, item) {
  const ex = db.exercises[item.ex];
  const last = ex.last;
  const t = { kg: null, reps: item.max, sets: item.sets, up: false, first: !last };
  // Light program (recovery): a shared exercise uses the item's light weight at the top of the range
  if (item.kg != null && db.programs && db.programs[db.activeProgram] && db.programs[db.activeProgram].light) return { ...t, kg: item.kg, reps: item.max, first: false };
  // Timed (plank): no fixed range. First time start at item.min, afterwards beat your best by one step.
  if (ex.type === "timed" && ex.fixed) { t.reps = item.min; t.kg = (last && last.kg) || 0; t.first = false; return t; }
  // settings.autoUp (Settings → Automatic progression, default Off since 0.27.0): when off the app never steps a target
  // by itself; the PT's next.json target or a repeat of last time decides (skating chat item 10)
  const auto = !!(db.settings && db.settings.autoUp);
  if (ex.type === "timed") { t.reps = last ? last.top + (auto ? ex.step : 0) : item.min; t.dyn = true; return t; }
  if (!last) {
    t.kg = ex.type === "weight" ? 0 : null;
    if (ex.type !== "timed") t.reps = item.min;
    return t;
  }
  t.kg = last.kg;
  // Only step up when every set used the same weight (a ramp like 55 then 64 repeats the heavier weight first)
  // (left and right may use different weights: compare within each side)
  const sameKg = ["L", "R", undefined].every((sd) => { const a = last.sets.filter((s) => s.side === sd); return a.every((s) => (s.kg || 0) === (a[0].kg || 0)); });
  const have = last.sets.reduce((n, x) => n + (grp(ex) > 1 && !x.side ? grp(ex) : 1), 0); // an old unsplit entry covers both sides
  const allTop = auto && sameKg && have >= item.sets && last.sets.every((s) => s.reps >= item.max);
  if (allTop) {
    if (ex.type === "timed") t.reps = last.top + ex.step;
    else if (ex.type === "weight" || (last.kg || 0) > 0) { t.kg = stepWeight(ex, last.kg || 0, 1); t.up = true; t.reps = item.min; }
    else t.reps = item.max; // bodyweight with no load: keep at top
  } else {
    t.reps = Math.min(item.max, Math.max(item.min, Math.max(...last.sets.map((s) => s.reps))));
  }
  return t;
}

export function targetText(db, item, t0) {
  const ex = db.exercises[item.ex];
  if (ex.tour) return "time + distance";
  const t = t0 || target(db, item);
  if (ex.type === "timed") return `${setsOf(ex, item)} × ${t.reps >= 120 ? Math.floor(t.reps / 60) + ":" + String(t.reps % 60).padStart(2, "0") : t.reps + " s"}${ex.fixed && t.kg ? " +" + fmtKg(t.kg) + "kg" : ""}`;
  const range = `${setsOf(ex, item)} × ${rangeText(ex, item, true)}`;
  if (t.first) return ex.type === "weight" ? `new · ${range}` : `BW · ${range}`;
  if (t.kg == null || t.kg === 0) return `BW · ${range}`;
  return `${fmtKg(t.kg)} ${unitOf(ex)} · ${range}`;
}

// 9000 -> "2 h 30 min" (skating tours, hikes: exercise.tour, logged afterwards as time + distance)
export const hm = (sec) => { const h = Math.floor(sec / 3600), m = Math.round((sec % 3600) / 60); return h ? `${h} h${m ? ` ${m} min` : ""}` : `${m} min`; };
// "64 kg × 12, 12" when every set used the same weight, "55×12 · 64×12" when the weight changed between sets
export function setsSummary(ex, sets, withUnit = true) {
  const u = withUnit ? " " + unitOf(ex) : "";
  if (ex.tour) return sets.map((x) => hm(x.reps)).join(", ");
  if (ex.type === "timed") {
    const g = grp(ex), ch = [];
    for (let i = 0; i < sets.length; i += g) ch.push(sets.slice(i, i + g).map((x) => x.reps).join("/"));
    const t = ch.join(", ") + " s";
    const w = Math.max(...sets.map((x) => x.kg || 0));
    return w ? `${t} +${fmtKg(w)}${u}` : t;
  }
  const ru = ex.repUnit ? " " + ex.repUnit : "";
  if (grp(ex) > 1 && sets.some((x) => x.side)) { // left/right pairs: "12 kg × 10/9, 10/10" or "12×10 L / 10×9 R"
    const ch = [];
    for (let i = 0; i < sets.length; i++) { const a = sets[i], b = a.side === "L" && sets[i + 1] && sets[i + 1].side === "R" ? sets[++i] : null; ch.push(b ? [a, b] : [a]); }
    const k0 = sets[0].kg || 0;
    if (sets.every((x) => (x.kg || 0) === k0)) return `${k0 ? fmtKg(k0) + u : "BW"} × ${ch.map((c) => c.map((x) => x.reps).join("/")).join(", ")}${ru}`;
    return ch.map((c) => c.map((x) => `${fmtKg(x.kg || 0)}×${x.reps}`).join("/")).join(" · ") + ru + u;
  }
  const kgs = sets.map((x) => x.kg || 0);
  if (kgs.every((k) => k === kgs[0])) return `${kgs[0] ? fmtKg(kgs[0]) + u : "BW"} × ${sets.map((x) => x.reps).join(", ")}${ru}`;
  return sets.map((x) => `${fmtKg(x.kg || 0)}×${x.reps}`).join(" · ") + ru + u;
}

export function lastText(ex) {
  if (!ex.last) return "Last: –";
  if (ex.last.baseline) return ex.type === "timed" ? `Start: ${ex.last.top} s` : `Start: ${ex.last.kg ? fmtKg(ex.last.kg) + " " + unitOf(ex) : "BW"}`;
  return `Last: ${setsSummary(ex, ex.last.sets)}`;
}

export function newSession(db, letter) {
  const id = new Date().toISOString();
  const s = { id, program: db.activeProgram, workout: letter, startedAt: id, finishedAt: null, warmup: false, warmStart: null, warmAt: null, warmSec: 0, entries: {} };
  db.sessions[id] = s;
  return s;
}

// Free workout (0.37.0): a one-off outside every program. program "free" keeps it out of the rotation, the round and the counts;
// all exercises are session.extra. past = logged afterwards (own date, no timers). It never changes exercise.last.
export const FREE = "F";
export function newFree(db, { name = "", date = today(), past = false } = {}) {
  const id = new Date().toISOString(), now = date === today();
  const s = { id, free: true, program: "free", workout: FREE, name, startedAt: now ? id : new Date(date + "T12:00:00").toISOString(), finishedAt: null, warmup: false, warmStart: null, warmAt: null, warmSec: 0, entries: {}, extra: [] };
  if (past || !now) s.past = true;
  db.sessions[id] = s;
  return s;
}

// Finished free workouts, newest first
export const recentFree = (db, n = 8) => Object.values(db.sessions).filter((s) => s.free && s.finishedAt).sort((a, b) => b.startedAt.localeCompare(a.startedAt) || b.id.localeCompare(a.id)).slice(0, n);
// The exercises of an earlier free workout as items for a new one: same sets, starting from what was done then (item.prev)
export function repeatFree(db, s) {
  const plan = new Map((s.extra || []).map((i) => [i.ex, i]));
  return [...new Set([...plan.keys(), ...Object.keys(s.entries)])].filter((id) => db.exercises[id] && s.entries[id] && s.entries[id].sets.length).map((id) => {
    const ex = db.exercises[id], sets = s.entries[id].sets.map(lastSet), top = Math.max(...sets.map((x) => x.reps)), i = plan.get(id) || {};
    if (ex.tour) return { ex: id, sets: 1, min: top, max: top };
    const g = grp(ex), n = Math.ceil(sets.length / g) * g;
    return { ex: id, sets: n, min: ex.type === "timed" ? top : i.min || top, max: ex.type === "timed" ? top : i.max || top, prev: { date: s.startedAt, sets } };
  });
}

export function entryFor(session, exId) {
  if (!session.entries[exId]) session.entries[exId] = { status: "todo", sets: [] };
  return session.entries[exId];
}

export function itemState(session, item) {
  if (!session) return { status: "todo", sets: [] };
  const e = session.entries[item.ex];
  if (!e) return { status: "todo", sets: [] };
  if (e.status === "todo" && e.sets.length >= item.sets) return { ...e, status: "done" };
  return e;
}

// The exercises of one session: the workout's items, with today-only swaps (session.swaps: original id -> new id)
// and today-only additions (session.extra) applied. The program itself is never changed by these.
// Short version (w.short, from the PT): used when the session is marked short
export const baseItems = (w, session) => (session && session.short && w.short && w.short.length ? w.short : w.items);
// item.dated = [[YYYY-MM-DD, seconds], …]: a timed item whose duration follows the PT's weekly table (S3 Z2 by week);
// the latest date on or before today wins. Editing the time in Programs removes the schedule.
export const today = () => new Date().toLocaleDateString("sv-SE");
// program.shortDates = [[from, to], …] (YYYY-MM-DD, inclusive): the Short version is the default on those days (lighter week)
export const shortDay = (p) => { const d = today(); return !!(p && p.shortDates && p.shortDates.some(([a, b]) => d >= a && d <= b)); };
export function dated(it) {
  if (!it.dated) return it;
  let v = null; const d = today();
  for (const [day, sec] of it.dated) if (day <= d) v = sec;
  return v == null ? it : { ...it, min: v, max: v };
}
export function sessionItems(w, session) {
  if (!session || (!session.swaps && !session.extra && !session.short && !session.plus)) return (session && session.short && w.short && w.short.length ? w.short : w.items).map(dated);
  const sw = session.swaps || {};
  const list = [...baseItems(w, session).map(dated).map((it) => (sw[it.ex] ? { ...it, ex: sw[it.ex], today: true } : it)), ...(session.extra || [])];
  // exercises already logged that the short version leaves out stay in the list
  for (const it of w.items) { const ex = sw[it.ex] || it.ex; if (session.entries[ex] && !list.some((x) => x.ex === ex)) list.push({ ...it, ex }); }
  // session.plus: extra sets added today with "+ Set" (entries, so 2 per set for left/right exercises); the program is unchanged
  const pl = session.plus || {};
  return list.map((it) => (pl[it.ex] ? { ...it, sets: it.sets + pl[it.ex] } : it));
}

// One set as kept in exercise.last (left/right kept, so "Last:" shows pairs)
export const lastSet = (s) => ({ kg: s.kg, reps: s.reps, ...(s.side ? { side: s.side } : {}) });

// Close the session: copy each exercise's result to exercise.last
export function finishSession(db, session) {
  session.finishedAt = session.past ? session.startedAt : new Date().toISOString();
  if (session.free) { // only what was done stays in the log
    for (const [id, e] of Object.entries(session.entries)) if (!e.sets.length && !e.note) delete session.entries[id];
    return;
  }
  const p = db.programs && db.programs[session.program];
  const w = (p ? p.workouts : db.workouts)[session.workout];
  for (const item of sessionItems(w, session)) {
    const e = session.entries[item.ex];
    if (!e || !e.sets.length) continue;
    if (p && p.light && item.kg != null) continue; // light sets of a shared exercise don't change its progress
    const ex = db.exercises[item.ex];
    if (ex.alias) continue; // an extra round of cardio doesn't change the exercise's last
    const kg = e.sets[e.sets.length - 1].kg;
    ex.last = { date: session.finishedAt, kg, sets: e.sets.map(lastSet), top: Math.max(...e.sets.map((s) => s.reps)) };
  }
}

// Take an exercise out of every program (full and short lists) and out of the open session
export function dropExercise(db, id) {
  const gone = (i) => i.ex !== id;
  for (const w of [...Object.values(db.programs || {}).flatMap((p) => Object.values(p.workouts || {})), ...Object.values(db.workouts || {})]) {
    w.items = w.items.filter(gone); if (w.short) w.short = w.short.filter(gone);
  }
  const s = openSession(db); if (!s) return;
  if (s.extra) s.extra = s.extra.filter(gone);
  for (const [from, to] of Object.entries(s.swaps || {})) if (from === id || to === id) delete s.swaps[from];
  delete s.entries[id];
}

// Set the "current weight" by hand (typed in Settings). Today's target starts from it.
export function setCurrent(ex, value) {
  const date = new Date().toISOString();
  if (ex.type === "timed") ex.last = { date, kg: null, sets: [{ kg: null, reps: value }], top: value, baseline: true };
  else ex.last = { date, kg: value, sets: [{ kg: value, reps: 0 }], top: 0, baseline: true };
}

export function currentText(ex) {
  if (!ex.last) return "–";
  if (ex.type === "timed") return ex.last.top + " s";
  return ex.last.kg ? fmtKg(ex.last.kg) + " " + unitOf(ex) : "BW";
}

// Training or light (0.44.0, the PT's rule): stretching (HM2), recovery (RC4) and walks are light, a day with only those is
// a rest day. A misc workout is light when it holds only stretches or walking, unless the user chose (session.light).
const LIGHT_PROGS = ["hm2", "rc4"], LIGHT_CATS = ["Mobility & recovery", "Morning flow"];
export function isLight(db, s) {
  if (!s.free) return LIGHT_PROGS.includes(s.program);
  if (s.light != null) return s.light;
  const ids = Object.entries(s.entries).filter(([, e]) => e.sets.length).map(([id]) => id.split("#")[0]);
  return ids.length > 0 && ids.every((id) => id === "hike" || LIGHT_CATS.includes((db.exercises[id] && db.exercises[id].cat) || CATS[id]));
}
const dkey = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
// Training days in a row up to today (or yesterday, while today has no training yet), by the phone's own dates
export function trainStreak(db) {
  const days = new Set(Object.values(db.sessions).filter((s) => s.finishedAt && !isLight(db, s)).map((s) => dkey(new Date(s.startedAt))));
  const d = new Date(); d.setHours(12, 0, 0, 0);
  const today = days.has(dkey(d)); if (!today) d.setDate(d.getDate() - 1);
  const to = new Date(d); let n = 0;
  while (days.has(dkey(d))) { n++; d.setDate(d.getDate() - 1); }
  const from = new Date(d); from.setDate(from.getDate() + 1);
  const f = (x, m = true) => x.toLocaleDateString("en-GB", m ? { day: "numeric", month: "short" } : { day: "numeric" });
  return { n, today, span: !n ? "" : n === 1 ? f(to) : from.getMonth() === to.getMonth() ? `${f(from, false)}–${f(to)}` : `${f(from)} – ${f(to)}`, rest: days.size ? f(d) : "" };
}
