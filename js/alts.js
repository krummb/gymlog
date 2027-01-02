// Alternative exercises shown in the hint line (ids, best first). Only shown if they exist and are not already in today's workout.
export const ALTS = {
  skater_bound: ["lateral_step_up", "slider_lateral_push"], lateral_step_up: ["skater_bound"], slider_lateral_push: ["db_lateral_lunge", "skater_bound", "cossack_squat"], cossack_squat: ["slider_lateral_push", "db_lateral_lunge"], db_lateral_lunge: ["slider_lateral_push"], cardio_z2: ["backpack_walk"], band_ext_rotation: ["db_side_ext_rotation"], db_side_ext_rotation: ["band_ext_rotation"], backpack_walk: ["cardio_z2"],
  db_sl_rdl: ["db_rdl"], copenhagen_short: ["side_plank"], copenhagen_long: ["copenhagen_short"], side_plank: ["copenhagen_short", "suitcase_carry"], suitcase_carry: ["side_plank"], cable_hip_abduction: [], low_walk: ["skating_crouch_hold"], skating_crouch_hold: ["low_walk", "skating_crouch_hold"], straight_arm_pulldown: ["reverse_fly"], ball_leg_curl: ["seated_leg_curl", "prone_leg_curl"], seated_leg_curl: ["ball_leg_curl"],
  db_bench: ["bench_press", "push_up"], seated_row: ["one_arm_cable_row", "inverted_row"], db_shoulder_press: ["overhead_press"],
  cable_lateral: ["lateral_raise"], triceps_pushdown: ["overhead_triceps_ext"], face_pull: ["reverse_fly"],
  goblet_squat: ["back_squat"], db_rdl: ["barbell_rdl"], db_split_squat: ["db_reverse_lunge", "db_step_up"],
  hanging_knee_raise: ["cable_crunch", "ab_wheel"], pull_up: ["chin_up", "lat_pulldown"], incline_db_press: ["chest_press", "push_up"],
  one_arm_row: ["chest_supported_row", "one_arm_cable_row", "inverted_row"], chest_supported_row: ["one_arm_row"], reverse_fly: ["face_pull"], lateral_raise: ["cable_lateral"],
  cable_curl: ["hammer_curl", "incline_db_curl"], dips: ["push_up"], deadlift: ["trap_bar_deadlift", "barbell_rdl"],
  db_bulgarian: ["db_reverse_lunge"], ham_curl: ["prone_leg_curl"], prone_leg_curl: [], hip_thrust: ["db_hip_thrust", "glute_bridge"], db_hip_thrust: ["hip_thrust", "glute_bridge"], glute_bridge: ["hip_thrust", "db_hip_thrust"],
  plank: ["ab_wheel", "pallof_press"],
  back_squat: ["goblet_squat"], bench_press: ["db_bench"], overhead_press: ["db_shoulder_press"], barbell_rdl: ["db_rdl"],
  trap_bar_deadlift: ["deadlift"], chin_up: ["pull_up"], weighted_pull_up: ["pull_up"], weighted_dips: ["dips"], push_up: ["db_bench"],
  inverted_row: ["seated_row"], ab_wheel: ["plank"], back_extension: ["hip_thrust"], cable_fly: ["incline_db_press"],
  one_arm_cable_row: ["one_arm_row"], overhead_triceps_ext: ["triceps_pushdown"], incline_db_curl: ["cable_curl"], hammer_curl: ["cable_curl"],
  cable_pull_through: ["db_rdl"], cable_crunch: ["hanging_knee_raise"], pallof_press: ["plank", "cable_woodchop"], cable_woodchop: ["pallof_press"], calf_raise: ["sl_calf_raise"], sl_calf_raise: ["calf_raise"], db_reverse_lunge: ["db_split_squat"], db_step_up: ["db_split_squat"],
};

// Groups for the Exercises screen (ids not listed fall under "Other")
export const CAT_ORDER = ["Chest & push", "Back & pull", "Shoulders", "Arms", "Legs: squat & lunge", "Legs: hinge & glutes", "Balance & skating", "Core & carry", "Cardio", "Mobility & recovery", "Morning flow", "Forearms & grip", "Other"];
const C = (cat, ids) => Object.fromEntries(ids.map((i) => [i, cat]));
export const CATS = {
  ...C("Chest & push", ["db_bench", "incline_db_press", "bench_press", "push_up", "cable_fly", "dips", "weighted_dips", "chest_press"]),
  ...C("Back & pull", ["seated_row", "one_arm_row", "one_arm_cable_row", "inverted_row", "scap_pull_up", "pull_up", "pull_up_negative", "chin_up", "weighted_pull_up", "lat_pulldown"]),
  ...C("Shoulders", ["db_shoulder_press", "overhead_press", "shoulder_press", "cable_lateral", "lateral_raise", "face_pull", "reverse_fly", "deltoid_fly"]),
  ...C("Arms", ["triceps_pushdown", "overhead_triceps_ext", "cable_curl", "incline_db_curl", "hammer_curl", "biceps_curl"]),
  ...C("Legs: squat & lunge", ["goblet_squat", "back_squat", "db_split_squat", "db_bulgarian", "db_reverse_lunge", "db_step_up", "leg_press", "leg_extension", "calf_raise"]),
  ...C("Legs: hinge & glutes", ["deadlift", "trap_bar_deadlift", "db_rdl", "barbell_rdl", "prone_leg_curl", "ham_curl", "back_extension", "cable_pull_through", "hip_thrust", "db_hip_thrust", "glute_bridge"]),
  ...C("Balance & skating", ["single_leg_balance", "copenhagen_short", "copenhagen_long", "cable_hip_abduction", "tibialis_raise", "skater_bound", "lateral_step_up", "slider_lateral_push", "db_lateral_lunge", "low_walk", "skating_crouch_hold"]),
  ...C("Mobility & recovery", ["band_ext_rotation", "db_side_ext_rotation", "hip_flexor_stretch", "thoracic_rotation", "ankle_mobility", "neck_iso", "cat_cow", "figure4_stretch", "supine_hamstring", "calf_stretch", "childs_pose", "thread_needle", "adductor_rock_back", "hip_switch_90_90", "worlds_greatest_stretch", "downward_dog", "doorway_chest_stretch"]),
  ...C("Morning flow", ["arm_swings", "body_wave", "dead_arms", "trunk_twist", "marches", "light_bounces", "golf_swings", "ballet_squat", "horse_stance", "body_tapping", "slow_breathing"]),
  chest_supported_row: "Back & pull", suitcase_carry: "Core & carry", cable_woodchop: "Core & carry", cossack_squat: "Balance & skating", lateral_step_down: "Balance & skating", sl_calf_raise: "Legs: squat & lunge",
  ...C("Forearms & grip", ["dead_hang", "wrist_curl", "reverse_wrist_curl", "forearm_rotation", "finger_extension"]),
  ...C("Cardio", ["cardio_4x4", "cardio_z2", "backpack_walk", "skating_tour", "hike"]),
  db_sl_rdl: "Legs: hinge & glutes", straight_arm_pulldown: "Back & pull", ball_leg_curl: "Legs: hinge & glutes", seated_leg_curl: "Legs: hinge & glutes", bfr_leg_extension: "Legs: squat & lunge", side_plank: "Core & carry",
  ...C("Core & carry", ["bird_dog", "dead_bug", "glute_bridge_hold", "plank", "hanging_knee_raise", "ab_wheel", "cable_crunch", "pallof_press", "farmers_carry"]),
};

// Recommended rest between sets, as written in the PT how-to docs
const R = (txt, ids) => Object.fromEntries(ids.map((i) => [i, txt]));
export const REST_TEXT = {
  ...R("none, 10 s get-ready and on to the next", ["arm_swings", "body_wave", "dead_arms", "trunk_twist", "marches", "light_bounces", "golf_swings", "ballet_squat", "horse_stance", "body_tapping", "slow_breathing"]),
  ...R("switch sides, no extra rest", ["thread_needle", "adductor_rock_back"]), worlds_greatest_stretch: "none",
  ...R("30 s", ["hip_switch_90_90", "downward_dog", "doorway_chest_stretch"]), chest_supported_row: "90 s", cossack_squat: "60–90 s", lateral_step_down: "60 s per leg", sl_calf_raise: "45–60 s per leg",
  ...R("45–60 s per side", ["suitcase_carry", "cable_woodchop"]),
  ...R("90–120 s", ["db_bench", "seated_row", "db_shoulder_press", "goblet_squat", "db_rdl", "incline_db_press", "dips", "hip_thrust", "inverted_row", "db_reverse_lunge", "db_step_up"]),
  ...R("60–90 s", ["face_pull", "calf_raise", "hanging_knee_raise", "cable_curl", "ham_curl", "push_up", "ab_wheel", "back_extension", "cable_fly", "overhead_triceps_ext", "incline_db_curl", "hammer_curl", "cable_pull_through", "cable_crunch"]),
  ...R("2–3 min", ["pull_up", "deadlift", "back_squat", "bench_press", "overhead_press", "barbell_rdl", "trap_bar_deadlift", "chin_up", "weighted_pull_up", "weighted_dips"]),
  ...R("Superset: no rest between the pair, 60–90 s after it", ["cable_lateral", "triceps_pushdown", "reverse_fly", "lateral_raise"]),
  ...R("60–90 s per side", ["one_arm_row", "one_arm_cable_row"]),
  db_split_squat: "about 90 s, after both legs", db_bulgarian: "90–120 s, after both legs", prone_leg_curl: "60–90 s, after both legs",
  farmers_carry: "about 90 s", single_leg_balance: "30 s between legs", copenhagen_short: "45–60 s per side", copenhagen_long: "60 s per side",
  cable_hip_abduction: "45–60 s per side", side_plank: "30–45 s per side", tibialis_raise: "45–60 s", skater_bound: "2 min", lateral_step_up: "60–90 s per side", slider_lateral_push: "60 s per side",
  bird_dog: "30 s", dead_bug: "30 s", glute_bridge_hold: "30 s", cat_cow: "none, straight on to the next exercise", figure4_stretch: "switch sides, no extra rest", supine_hamstring: "switch sides, no extra rest", calf_stretch: "switch sides, no extra rest", childs_pose: "none, it's the finish",
  low_walk: "60–90 s", skating_crouch_hold: "60–90 s", scap_pull_up: "60 s, then the pull-ups", pull_up_negative: "2–3 min after the strict sets, then done", straight_arm_pulldown: "60–90 s", db_lateral_lunge: "60–90 s per side", ball_leg_curl: "60–90 s", band_ext_rotation: "30–45 s per side", db_side_ext_rotation: "30–45 s per side", dead_hang: "45–60 s", hip_flexor_stretch: "none between sides", thoracic_rotation: "none between sides", ankle_mobility: "none between sides", neck_iso: "a few seconds between directions", wrist_curl: "30–45 s", reverse_wrist_curl: "30–45 s", forearm_rotation: "30–45 s per side", finger_extension: "30 s", seated_leg_curl: "60–90 s", db_sl_rdl: "60–90 s per leg", cardio_4x4: "the easy part of your ladder level (2–3 min)", cardio_z2: "continuous", backpack_walk: "continuous", bfr_leg_extension: "30 s between sets, cuffs stay on", plank: "about 60 s", pallof_press: "45–60 s per side",
};

// First sets when a spare exercise is added to a workout by hand: [sets, min, max] (entries: left and right count as two where they are logged apart)
export const DEFS = {
  thread_needle: [4, 30, 30], adductor_rock_back: [2, 8, 8], hip_switch_90_90: [2, 6, 6], worlds_greatest_stretch: [1, 4, 4], downward_dog: [2, 30, 30], doorway_chest_stretch: [2, 30, 30],
  chest_supported_row: [3, 10, 12], suitcase_carry: [4, 30, 30], cossack_squat: [2, 6, 6], lateral_step_down: [4, 8, 8], cable_woodchop: [4, 10, 10], sl_calf_raise: [4, 10, 10],
};
