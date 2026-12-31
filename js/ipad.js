// GymLog iPad viewer (1.0, 2026-12-11): read-only, landscape, for planning at home.
// Reads gymlog.json and next.json from the data repo with its own READ-ONLY token, keeps a copy for offline,
// and never writes anything back (no push code is imported). The phone's data key (gymlog.v1) is never touched.
import * as L from "./logic.js";
import { GUIDES } from "./guides.js";
import { LOOPS } from "./loops.js";
import { ALTS, CATS, CAT_ORDER, REST_TEXT } from "./alts.js";

const CFG = "gymlog.view.v1", DATA = "gymlog.view.data", NEXT = "gymlog.view.next";
const rd = (k) => { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } };
const wr = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
const cfg = () => ({ repo: "krummb/gymlog-data", branch: "main", token: "", fetched: null, err: null, ...(rd(CFG) || {}) });
const setCfg = (p) => wr(CFG, { ...cfg(), ...p });

let db = rd(DATA), next = rd(NEXT);
const ui = { screen: db ? "overview" : "settings", prog: null, letter: null, cat: null, ex: null, busy: false };
const $ = (s) => document.querySelector(s);
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const baseId = (id) => String(id).split("#")[0];
const dur = (s) => (s >= 120 ? `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}` : `${s} s`);
const clock = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
const fmtDay = (iso) => new Date(iso).toLocaleDateString("en-GB", { day: "numeric", month: "short" });

// ---------- reading the repo ----------
async function get(path) {
  const c = cfg();
  const r = await fetch(`https://api.github.com/repos/${c.repo}/contents/${path}?ref=${encodeURIComponent(c.branch)}`,
    { headers: { Authorization: `Bearer ${c.token}`, Accept: "application/vnd.github.raw+json", "X-GitHub-Api-Version": "2022-11-28" }, cache: "no-store" });
  if (r.status === 404) return null;
  if (!r.ok) throw new Error(r.status === 401 || r.status === 403 ? "Token refused (check it and its access to gymlog-data)" : `GitHub said ${r.status}`);
  return JSON.parse(await r.text());
}
async function refresh() {
  if (!cfg().token || ui.busy) return;
  if (!navigator.onLine) { setCfg({ err: "Offline: showing the last copy" }); render(); return; }
  ui.busy = true; render();
  try {
    const [d, n] = await Promise.all([get("gymlog.json"), get("next.json")]);
    if (d) { db = d; wr(DATA, d); }
    next = n; wr(NEXT, n);
    setCfg({ fetched: new Date().toISOString(), err: d ? null : "The repo has no gymlog.json yet" });
    if (db && ui.screen === "settings" && !cfg().err) ui.screen = "overview";
  } catch (e) { setCfg({ err: String(e.message || e) }); }
  ui.busy = false; render();
}

// ---------- data helpers ----------
const progs = () => Object.entries(db.programs || {}).filter(([, p]) => !p.deleted);
const prog = () => db.programs[ui.prog] || db.programs[db.activeProgram];
const letters = (p) => L.LETTERS.filter((l) => p.workouts[l]);
const exOf = (id) => db.exercises[id] || { name: id, type: "weight" };
const finished = () => Object.values(db.sessions || {}).filter((s) => s.finishedAt).sort((a, b) => b.startedAt.localeCompare(a.startedAt));
const lastOfWorkout = (pid, l) => finished().find((s) => (s.program || db.activeProgram) === pid && s.workout === l);
const nextOf = (p) => { const done = finished().filter((s) => (s.program || db.activeProgram) === (ui.prog || db.activeProgram)); const ls = letters(p); const last = done[0]; return last ? ls[(ls.indexOf(last.workout) + 1) % ls.length] : ls[0]; };
// PT targets are for the training programs, not the light ones (same as the phone)
const pt = (id) => { if (prog().light) return null; const t = next && next.targets && next.targets[baseId(id)]; return t || null; };
const catOf = (id) => { const c = exOf(id).cat || CATS[baseId(id)]; return CAT_ORDER.includes(c) ? c : "Other"; };
const inProg = (id) => { const p = prog(); return letters(p).filter((l) => p.workouts[l].items.some((i) => i.ex === id)); };
const repsOf = (ex, it) => { const d = L.dated(it); return ex.type === "timed" ? dur(d.min) + (ex.per === "leg" || ex.per === "side" ? "/" + ex.per : "") : L.rangeText(ex, d, true); };
const stepOf = (ex) => (ex.type === "timed" || ex.type === "bodyweight" && !ex.step ? "—" : ex.scale ? "scale" : L.fmtKg(ex.step));
// The PT text with this list's own set count (the short version has fewer sets), like the phone
const ptText = (id, it) => { const t = pt(id); return t ? t.target.replace(/\d+(?=\s*[×x]\s*\d)/, L.setsOf(exOf(id), it)) : ""; };
// This week's list of a workout: Short in the PT's lighter week
const isShort = (p, w) => L.shortDay(p) && !!(w.short && w.short.length);
const itemsNow = (p, w) => (isShort(p, w) ? w.short : w.items);
const planOf = (id, it) => { const t = ptText(id, it); if (t) return t; const ex = exOf(id); return `${L.setsOf(ex, it)} × ${repsOf(ex, it)}`; };
function history(id, n = 5) {
  const out = [];
  for (const s of finished()) { const e = s.entries && s.entries[id]; if (e && e.sets && e.sets.length) out.push({ day: fmtDay(s.startedAt) + (s.free ? " · misc" : ""), txt: L.setsSummary(exOf(id), e.sets), note: e.note }); if (out.length >= n) break; }
  return out;
}

// ---------- screens ----------
function overview() {
  const p = prog(), nx = nextOf(p);
  return `<div class="ov" style="grid-template-columns:repeat(${letters(p).length},minmax(0,1fr))">${letters(p).map((l) => {
    const w = p.workouts[l], last = lastOfWorkout(ui.prog || db.activeProgram, l);
    const cls = l === nx ? "nx" : last ? "dn" : "";
    return `<section class="col ${cls}"><button class="colh" data-act="openw" data-v="${l}"><b><i>${l}</i> ${esc(w.name)}</b>
      <small>${isShort(p, w) ? "Short · " : ""}${itemsNow(p, w).length} exercises · ${last ? "last " + fmtDay(last.startedAt) : "not done yet"}${l === nx ? " · next" : ""}</small></button>
      ${itemsNow(p, w).map((it) => `<button class="ovr" data-act="openex" data-v="${it.ex}"><span>${esc(exOf(it.ex).name)}${it.opt ? ' <em>opt</em>' : ""}</span><small>${esc(planOf(it.ex, it))}</small></button>`).join("")}</section>`;
  }).join("")}</div>`;
}

function programs() {
  const p = prog(), pid = ui.prog || db.activeProgram, ls = letters(p);
  const l = ls.includes(ui.letter) ? ui.letter : nextOf(p), w = p.workouts[l];
  const rows = (items) => items.map((it, i) => { const ex = exOf(it.ex);
    return `<button class="prow" data-act="openex" data-v="${it.ex}"><span class="g">${i + 1}</span><b>${esc(ex.name)}${it.opt ? " <em>opt</em>" : ""}${it.ss ? " <em>SS</em>" : ""}</b><span class="y">${L.setsOf(ex, it)}</span><span class="gr">${repsOf(ex, it)}</span><span class="y">${stepOf(ex)}</span><span class="am">${clock(L.restFor(db, ex))}</span><span class="tl">${esc(ptText(it.ex, it))}</span></button>`; }).join("");
  const head = `<div class="phead"><span>#</span><span>Exercise</span><span>Sets</span><span>Reps</span><span>Step</span><span>Rest</span><span>PT next</span></div>`;
  return `<div class="two">
    <aside class="left">
      <div class="box"><div class="path">gym:\\programs\\*.*</div>${progs().map(([id, q]) => `<button class="lrow ${id === pid ? "sel" : ""}" data-act="prog" data-v="${id}"><i>${esc(q.code || id)}</i><span>${esc(q.name)}</span><small>${finished().filter((s) => (s.program || db.activeProgram) === id).length}${id === db.activeProgram ? " · active" : ""}</small></button>`).join("")}</div>
      <div class="box grow"><div class="path">gym:\\${esc(p.code || pid)}\\*.*</div>${ls.map((x) => { const last = lastOfWorkout(pid, x);
        return `<button class="wrow ${x === l ? "sel" : ""} ${x === nextOf(p) ? "nx" : last ? "dn" : ""}" data-act="openw" data-v="${x}"><i>${x}</i><span><b>${esc(p.workouts[x].name)}</b><small>${isShort(p, p.workouts[x]) ? "Short · " : ""}${itemsNow(p, p.workouts[x]).length} ex · ${last ? "last " + fmtDay(last.startedAt) : "not done yet"}${x === nextOf(p) ? " · next" : ""}</small></span></button>`; }).join("")}</div>
    </aside>
    <div class="box right"><div class="path"><span>gym:\\${esc(p.code || pid)}\\wo-${l}\\*.* · ${w.items.length} exercises · rest between exercises ${clock(p.restBetween ?? db.settings.restSec)}</span>${w.short && w.short.length ? `<span class="y">Full · ${w.items.length} | Short · ${w.short.length}${isShort(p, w) ? " (this week)" : ""}</span>` : ""}</div>
      ${head}${rows(w.items)}
      ${w.short && w.short.length ? `<div class="sub">Short version${isShort(p, w) ? " · this week" : ""}</div>${head}${rows(w.short)}` : ""}
    </div></div>`;
}

function exercises() {
  const ids = Object.keys(db.exercises).filter((id) => !db.exercises[id].alias);
  const groups = CAT_ORDER.map((c) => ({ c, ids: ids.filter((id) => catOf(id) === c).sort((a, b) => exOf(a).name.localeCompare(exOf(b).name)) })).filter((g) => g.ids.length);
  const cur = ui.ex && db.exercises[ui.ex] ? ui.ex : null;
  const open = ui.cat || (cur ? catOf(cur) : null);
  const list = groups.map((g) => { const n = g.ids.filter((id) => inProg(id).length).length;
    return `<button class="cat ${g.c === open ? "op" : ""}" data-act="cat" data-v="${esc(g.c)}"><span>${g.c === open ? "▾" : "▸"} ${esc(g.c)}</span><small>${g.ids.length}${n ? " · " + n + " in program" : ""}</small></button>
      ${g.c === open ? g.ids.map((id) => { const ex = exOf(id); return `<button class="erow ${id === cur ? "sel" : ""}" data-act="openex" data-v="${id}"><span>${esc(ex.name)}</span><i>${inProg(id).join(" ")}</i><small>${ex.last ? esc(ex.last.kg ? L.fmtKg(ex.last.kg) + " " + L.unitOf(ex) : ex.type === "timed" ? ex.last.top + " s" : "BW") : ""}</small></button>`; }).join("") : ""}`; }).join("");
  return `<div class="two"><aside class="box left wide"><div class="path">gym:\\exercises\\*.* · ${ids.length} · letters = ${esc(prog().code || "")} workouts</div>${list}</aside>
    <div class="box right">${cur ? detail(cur) : `<p class="hint">Pick an exercise on the left.</p>`}</div></div>`;
}

function detail(id) {
  const ex = exOf(id), g = GUIDES[baseId(id)] || {}, t = pt(id), h = history(id), alts = (ALTS[baseId(id)] || []).filter((a) => db.exercises[a]);
  return `<div class="det"><div class="dmain">
    <div class="dh"><h1>${esc(ex.name)}</h1><i>${inProg(id).join(" ")}</i>${t ? `<span class="y">${esc(t.target)}</span>` : ""}</div>
    ${ex.cue || g.cue ? `<p class="cue">${esc(ex.cue || g.cue)}</p>` : ""}
    ${t && t.note ? `<p class="tl">PT: ${esc(t.note)}</p>` : ""}
    ${g.steps ? `<h2>How</h2><ol>${g.steps.map((s) => `<li>${esc(s)}</li>`).join("")}</ol>` : ""}
    ${g.mistakes ? `<h2>Common mistakes</h2><p>${esc(g.mistakes)}</p>` : ""}
    ${(g.extra || []).map(([a, b]) => `<h2>${esc(a)}</h2><p>${esc(b)}</p>`).join("")}
    <div class="tiles">
      <div><small>Rest between sets</small><b class="am">${clock(L.restFor(db, ex))}</b>${REST_TEXT[baseId(id)] ? `<small> rec. ${esc(REST_TEXT[baseId(id)])}</small>` : ""}</div>
      <div><small>Weight</small><b class="y">${ex.type === "timed" ? "timed" : ex.scale ? "rack scale" : ex.step ? "step " + L.fmtKg(ex.step) + " kg" : "bodyweight"}</b></div>
      <div><small>Alternatives</small><b>${alts.length ? alts.map((a) => `<button class="lnk" data-act="openex" data-v="${a}">${esc(exOf(a).name)}</button>`).join(" · ") : "—"}</b></div>
    </div>
    <h2>Last ${h.length || ""} sessions</h2>${h.length ? `<div class="hist">${h.map((x) => `<span class="g">${x.day}</span><span class="gr">${esc(x.txt)}${x.note ? `<br><span class="tl">${esc(x.note)}</span>` : ""}</span>`).join("")}</div>` : `<p class="g">Not logged yet.</p>`}
  </div><div class="dside">
    <div class="pic"><img src="img/${baseId(id)}-1.webp" alt="" onerror="this.parentNode.classList.add('none')"><span>No picture</span></div>
    <img class="pic2" src="img/${baseId(id)}-${LOOPS.includes(baseId(id)) ? "loop-dark.avif" : "2.webp"}" alt="" onerror="this.remove()">
    <small class="g">Note</small><div class="note">${esc(ex.note) || '<span class="g">–</span>'}</div>
  </div></div>`;
}

function settings() {
  const c = cfg();
  return `<div class="box set">
    <h1>Read-only viewer</h1>
    <p>This iPad page only reads your synced data from <b>${esc(c.repo)}</b>. It never writes to it, and logging stays on the phone.</p>
    <label>Read-only token<input id="tok" type="password" placeholder="${c.token ? "saved · paste a new one to replace" : "github_pat_…"}" autocomplete="off"></label>
    <p class="g">A fine-grained GitHub token with access to gymlog-data only, permission Contents: <b>Read-only</b>. Stored only on this iPad.</p>
    <div class="btns"><button class="btn pri" data-act="refresh">${ui.busy ? "Reading…" : "Refresh now"}</button>${c.token ? `<button class="btn" data-act="forget">Forget token</button>` : ""}</div>
    <p>${c.err ? `<span class="am">${esc(c.err)}</span><br>` : ""}${c.fetched ? `Last read: ${new Date(c.fetched).toLocaleString("en-GB")}` : "Not read yet."}${next && next.targets ? ` · PT targets: ${Object.keys(next.targets).length}` : ""}</p>
    <p class="g">The data is re-read every time the page opens or comes back. GymLog ${esc(self.APP_VERSION || "")} · viewer</p></div>`;
}

// ---------- render + actions ----------
const TITLES = { overview: "Overview", programs: "Programs", exercises: "Exercises", settings: "Settings" };
function render() {
  const s = db ? ui.screen : "settings";
  const p = db && prog();
  const title = `GymLog\\${s !== "settings" && p ? esc(p.code || "") + "\\" : ""}${TITLES[s]}${s === "exercises" && ui.ex && db.exercises[ui.ex] ? "\\" + esc(exOf(ui.ex).name).replace(/ /g, "-") : ""}`;
  const c = cfg();
  $("#app").innerHTML = `<header class="title"><span>${title}</span><small>${ui.busy ? "reading…" : c.fetched ? "read-only · synced " + new Date(c.fetched).toLocaleString("en-GB", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" }) : "read-only"}</small></header>
    <main>${s === "overview" ? overview() : s === "programs" ? programs() : s === "exercises" ? exercises() : settings()}</main>
    <nav class="menu"><button disabled>Today (phone only)</button>${["programs", "exercises", "overview", "settings"].map((k) => `<button data-act="screen" data-v="${k}" class="${k === s ? "on" : ""}" ${!db && k !== "settings" ? "disabled" : ""}>${TITLES[k]}</button>`).join("")}</nav>`;
}
const ACT = {
  screen: (v) => { ui.screen = v; },
  prog: (v) => { ui.prog = v; ui.letter = null; },
  openw: (v) => { ui.letter = v; ui.screen = "programs"; },
  openex: (v) => { ui.ex = v; ui.cat = null; ui.screen = "exercises"; },
  cat: (v) => { ui.cat = ui.cat === v ? "-" : v; },
  refresh: () => { refresh(); },
  forget: () => { setCfg({ token: "" }); },
};
document.addEventListener("click", (e) => {
  const el = e.target.closest("[data-act]"); if (!el || el.disabled) return;
  const f = ACT[el.dataset.act]; if (!f) return;
  f(el.dataset.v); render();
  if (el.dataset.act !== "cat") $("main")?.scrollTo(0, 0);
});
document.addEventListener("change", (e) => {
  if (e.target.id === "tok" && e.target.value.trim()) { setCfg({ token: e.target.value.trim(), err: null }); e.target.value = ""; refresh(); }
});
document.addEventListener("visibilitychange", () => { if (document.visibilityState === "visible") refresh(); });
addEventListener("online", refresh);
render();
refresh();
if ("serviceWorker" in navigator) navigator.serviceWorker.register("./sw.js").catch(() => {});
