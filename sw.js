// Offline cache. Bump VERSION when files change.
importScripts("version.js");
const VERSION = "gymlog-" + self.APP_VERSION;
const FILES = ["./", "index.html", "css/c2.css", "fonts/plexmono-bold.woff", "js/app.js", "js/dlg.js", "js/logic.js", "js/store.js", "js/seed.js", "js/guides.js", "js/sync.js", "js/alts.js", "js/loops.js", "manifest.webmanifest", "ipad.html", "js/ipad.js", "css/ipad.css", "ipad.webmanifest", "version.js", "icon.svg", "icon-180.png", "icon-192.png", "icon-512.png"];
// Exercise pictures (img/<id>-1.webp, -2.webp) are precached best-effort: missing ones are skipped, a missing picture never breaks the install
const IDS = ["db_bench", "seated_row", "db_shoulder_press", "cable_lateral", "triceps_pushdown", "face_pull", "goblet_squat", "db_rdl", "db_split_squat", "calf_raise", "hanging_knee_raise", "pull_up", "incline_db_press", "one_arm_row", "reverse_fly", "lateral_raise", "cable_curl", "dips", "deadlift", "db_bulgarian", "ham_curl", "hip_thrust", "farmers_carry", "plank", "back_squat", "bench_press", "overhead_press", "barbell_rdl", "trap_bar_deadlift", "chin_up", "weighted_pull_up", "weighted_dips", "push_up", "inverted_row", "ab_wheel", "back_extension", "cable_fly", "one_arm_cable_row", "overhead_triceps_ext", "incline_db_curl", "hammer_curl", "cable_pull_through", "cable_crunch", "pallof_press", "db_reverse_lunge", "db_step_up", "prone_leg_curl", "db_hip_thrust", "glute_bridge", "single_leg_balance", "copenhagen_short", "copenhagen_long", "lateral_step_up", "skating_crouch_hold", "db_side_ext_rotation", "cable_hip_abduction", "side_plank", "tibialis_raise", "skater_bound", "slider_lateral_push", "low_walk", "db_sl_rdl", "cardio_4x4", "cardio_z2", "backpack_walk", "bfr_leg_extension", "straight_arm_pulldown", "db_lateral_lunge", "ball_leg_curl", "seated_leg_curl", "band_ext_rotation", "dead_hang", "hip_flexor_stretch", "thoracic_rotation", "ankle_mobility", "neck_iso", "wrist_curl", "reverse_wrist_curl", "forearm_rotation", "finger_extension", "cat_cow", "figure4_stretch", "childs_pose", "calf_stretch", "supine_hamstring", "glute_bridge_hold", "dead_bug", "bird_dog", "pull_up_negative", "scap_pull_up", "arm_swings", "body_wave", "dead_arms", "trunk_twist", "marches", "light_bounces", "golf_swings", "ballet_squat", "horse_stance", "body_tapping", "slow_breathing", "thread_needle", "adductor_rock_back", "hip_switch_90_90", "worlds_greatest_stretch", "downward_dog", "doorway_chest_stretch", "chest_supported_row", "suitcase_carry", "cossack_squat", "lateral_step_down", "cable_woodchop", "sl_calf_raise"];
const IMGS = IDS.flatMap((id) => [1, 2].map((n) => `img/${id}-${n}.webp`));
// Pictures live in their own cache that survives version updates: a picture that fails to download (bad reception)
// keeps its old copy instead of disappearing; one that is gone from the server (404) is dropped. Revalidated in the background on install (cheap 304s when unchanged).
const IMGCACHE = "gymlog-img";
const isImg = (url) => new URL(url).pathname.includes("/img/");
self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(VERSION).then((c) => c.addAll(FILES)));
  caches.open(IMGCACHE).then((c) => Promise.allSettled(IMGS.map((u) => fetch(u, { cache: "no-cache" }).then((r) => { if (r.ok) return c.put(u, r); if (r.status === 404) return c.delete(u); }))));
  // loops (img/<id>-loop-dark.avif) are not fetched here, only refreshed when this phone already has them, so a corrected one arrives
  caches.open(IMGCACHE).then((c) => c.keys().then((ks) => Promise.allSettled(ks.filter((k) => k.url.includes("-loop")).map((k) => fetch(k.url, { cache: "no-cache" }).then((r) => { if (r.ok) return c.put(k.url, r); if (r.status === 404) return c.delete(k); })))));
  self.skipWaiting();
});
self.addEventListener("activate", (e) => { e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== VERSION && k !== IMGCACHE).map((k) => caches.delete(k))))); self.clients.claim(); });
// Network with a 4 s limit (so updates arrive, but weak reception never hangs the app), cache as fallback.
// Pictures: cache first, network only for ones not cached yet.
const timeout = (p, ms) => new Promise((res, rej) => { const t = setTimeout(() => rej(new Error("timeout")), ms); p.then((r) => { clearTimeout(t); res(r); }, (e) => { clearTimeout(t); rej(e); }); });
self.addEventListener("fetch", (e) => {
  if (e.request.method !== "GET" || new URL(e.request.url).origin !== location.origin) return; // only our own files (never GitHub API calls)
  if (isImg(e.request.url)) {
    e.respondWith(caches.open(IMGCACHE).then((c) => c.match(e.request, { ignoreSearch: true }).then((hit) => hit || fetch(e.request).then((r) => { if (r.ok) c.put(e.request, r.clone()); return r; }))));
    return;
  }
  e.respondWith(timeout(fetch(e.request, { cache: "no-cache" }), 4000).then((r) => { const copy = r.clone(); caches.open(VERSION).then((c) => c.put(e.request, copy)); return r; })
    .catch(() => caches.match(e.request, { ignoreSearch: true }).then((hit) => hit || fetch(e.request))));
});
