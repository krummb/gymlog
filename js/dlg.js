// C2-style dialogs (0.25.0): replace the browser's prompt / confirm / alert.
// Rendered in their own layer outside #app, so render() (and the live timer's re-renders) never wipe them.
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

let layer = null, cur = null;

function ensureLayer() {
  if (layer) return layer;
  layer = document.createElement("div");
  layer.id = "cdlg";
  document.body.appendChild(layer);
  layer.addEventListener("click", (e) => {
    if (!cur) return;
    const b = e.target.closest("[data-cd]");
    if (b) {
      const a = b.dataset.cd;
      if (a === "ok") submit();
      else if (a === "cancel") finish(null);
      else if (a === "step") step(b.dataset.f, +b.dataset.d);
    } else if (e.target.classList.contains("overlay")) finish(null);
  });
  layer.addEventListener("keydown", (e) => {
    if (!cur) return;
    if (e.key === "Escape") { e.preventDefault(); finish(null); }
    else if (e.key === "Enter" && e.target.tagName === "INPUT") { e.preventDefault(); submit(); }
  });
  return layer;
}

function step(f, d) {
  const inp = layer.querySelector(`input[data-f="${f}"]`); if (!inp) return;
  const fd = cur.fields.find((x) => x.id === f);
  const v = parseInt(inp.value, 10);
  const n = Math.min(fd.max ?? 99, Math.max(fd.min ?? 1, (Number.isFinite(v) ? v : fd.min ?? 1) + d));
  inp.value = n;
}

function values() {
  const out = {};
  cur.fields.forEach((f) => { const i = layer.querySelector(`input[data-f="${f.id}"]`); out[f.id] = !i ? "" : i.type === "checkbox" ? i.checked : i.value; });
  return out;
}

function submit() {
  if (!cur) return;
  if (!cur.fields.length) { finish(true); return; }
  const v = values();
  const err = cur.validate ? cur.validate(v) : null;
  if (err) { layer.querySelector(".cderr").textContent = err; return; }
  finish(v);
}

function finish(v) {
  const c = cur; cur = null;
  if (layer) layer.innerHTML = "";
  c.resolve(v);
}

function fieldHtml(f) {
  if (f.check) return `<label class="chk"><input type="checkbox" data-f="${f.id}" ${f.value ? "checked" : ""}> ${esc(f.label)}</label>`;
  if (f.stepper) {
    return `<div class="cdrow"><label>${esc(f.label)}</label><span class="cdstep"><button class="btn sq" data-cd="step" data-f="${f.id}" data-d="-1" aria-label="Less">−</button><input data-f="${f.id}" inputmode="numeric" value="${esc(f.value)}"><button class="btn sq" data-cd="step" data-f="${f.id}" data-d="1" aria-label="More">+</button></span></div>`;
  }
  const pair = f.pair ? `<span class="cdsep">–</span><input data-f="${f.pair.id}" inputmode="${f.inputmode || "numeric"}" value="${esc(f.pair.value)}" aria-label="${esc(f.pair.label)}">` : "";
  return `<div class="cdrow"><label>${esc(f.label)}</label><span class="cdin"><input data-f="${f.id}"${f.type ? ` type="${f.type}"${f.max ? ` max="${esc(f.max)}"` : ""}` : ""}${f.ph ? ` placeholder="${esc(f.ph)}"` : ""} inputmode="${f.inputmode || "text"}" autocomplete="off" autocapitalize="off" value="${esc(f.value)}"${f.pair ? ` aria-label="${esc(f.pair.min || "min")}"` : ""}>${pair}${f.unit ? `<i>${esc(f.unit)}</i>` : ""}</span></div>`;
}

// opts: { title, msg, fields:[{id,label,value,unit,inputmode,stepper,min,max,pair:{id,value,label}}], ok, cancel (false = no cancel button), validate(values)->error|null, danger }
export function ask(opts) {
  ensureLayer();
  if (cur) finish(null);
  const fields = opts.fields || [];
  layer.innerHTML = `<div class="overlay cd"><div class="win" role="dialog" aria-label="${esc(opts.title || "GymLog")}">
    <div class="title"><span class="tname">${esc(opts.title || "GymLog")}</span>${opts.cancel === false ? "" : '<button class="x" data-cd="cancel" aria-label="Close">×</button>'}</div>
    <div class="detail">${opts.msg ? `<p class="cdmsg">${opts.msg}</p>` : ""}${fields.map(fieldHtml).join("")}<p class="cderr" role="alert"></p>
      <div class="cdbtns">${opts.cancel === false ? "" : `<button class="btn" data-cd="cancel">${esc(opts.cancel || "Cancel")}</button>`}<button class="btn primary${opts.danger ? " danger" : ""}" data-cd="ok">${esc(opts.ok || "OK")}</button></div></div></div></div>`;
  return new Promise((resolve) => {
    cur = { fields: fields.flatMap((f) => [f, ...(f.pair ? [{ id: f.pair.id }] : [])]), validate: opts.validate, resolve };
    const first = layer.querySelector("input");
    if (first) { first.focus(); first.select(); }
  });
}

export const cAlert = (msg, title) => ask({ title: title || "GymLog", msg: esc(msg), cancel: false });
export const cConfirm = (msg, ok, title, danger) => ask({ title: title || "GymLog", msg: esc(msg), ok: ok || "OK", danger }).then((r) => r === true);
export const cPrompt = (title, msg, value, o = {}) =>
  ask({ title, msg: msg ? esc(msg) : "", fields: [{ id: "v", label: o.label || "", value: value ?? "", inputmode: o.inputmode, unit: o.unit }], validate: o.validate, ok: o.ok }).then((r) => (r ? r.v : null));
