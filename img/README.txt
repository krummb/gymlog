Optional exercise pictures for the F3 info sheet and the small thumbnail.
Format: WebP with transparent background (so they work in light and dark mode). Name them <exercise id>-1.webp and <exercise id>-2.webp (e.g. db_bench-1.webp). Ids are the keys in js/guides.js.
Missing pictures are skipped (the sheet shows "Image coming"); the first one is also the thumbnail (cropped to a square from the centre).
Pictures are precached by sw.js for offline use: when a new exercise id is added, add it to IDS in sw.js too.
Current set: all 46 exercises (24 program + 22 extras), square crops (about 500 px) cut from four generated sheets on 2026-11-20, alpha kept. Only one picture per exercise so far (-1); -2 is optional.

No picture yet (0.11.0): prone_leg_curl, db_hip_thrust, glute_press.

Animated (0.12.0): db_bulgarian-1.webp and cable_crunch-1.webp are animated WebP loops converted from the user's GIFs (500 px, alpha kept). Animated WebP is the format for loops (smaller than GIF, full transparency).

0.23.1 (2026-11-30): pictures for the Home mobility stretches, collected by the user from the web (opaque backgrounds kept, padded to 500 px squares): cat_cow-1/2, glute_bridge_hold-1/2, hip_flexor_stretch-1/2, calf_stretch-1/2, figure4_stretch-1 (drawing) and -2 (animated WebP loop from the user's GIF), childs_pose-1, supine_hamstring-1, thoracic_rotation-1. 0.23.2: dead_bug-1 and bird_dog-1 added (user's web images; the dead bug one is a stock preview with the watermark cropped, a stop-gap until the user makes their own).

0.33.1 (2026-12-24): test release of 5 pictures in the new style "G, X-ray glow" (drawn by Claude, opaque dark blue background, 500 px): db_sl_rdl, cable_hip_abduction, bench_press (replaces the first one, which is in git history), side_plank, wrist_curl. Not final. Drawing scripts: tools/pictures on the `pictures` branch.

0.33.2 (2026-12-24): the same 5 pictures redrawn after the skating chat's review (project doc picture-review.md): transparent background, so they work in light and dark mode, slimmer figure, corrected poses. Released by the picture chat.

0.33.4 (2026-12-25): batch 2, ten new pictures from the skating chat's briefs (picture-review.md): copenhagen_short, ball_leg_curl, single_leg_balance, skater_bound, slider_lateral_push, low_walk, tibialis_raise, straight_arm_pulldown, pull_up_negative, cardio_4x4 (rower). side_plank: helper highlight on the upper side removed.

0.33.5 (2026-12-25): batch 3, ten new pictures: cardio_z2 (upright bike), backpack_walk, prone_leg_curl, dead_hang, ankle_mobility, neck_iso, band_ext_rotation, reverse_wrist_curl, forearm_rotation, finger_extension. ball_leg_curl and tibialis_raise corrected after the skating chat's review. All 25 pictures in this style re-rendered: the thumbs were on the wrong side of the hands. Every exercise in the programs now has a picture.

0.33.6 (2026-12-25): the 17 skating program exercises that still had the first picture set (or a web picture) redrawn in the new style: pallof_press, db_bench, pull_up, one_arm_row, db_shoulder_press, face_pull, bird_dog, deadlift, db_bulgarian (was animated), calf_raise, hip_thrust, back_extension, seated_row, incline_db_press, reverse_fly (now the machine), hanging_knee_raise, goblet_squat. Corrected after review: neck_iso, band_ext_rotation, forearm_rotation; clearer hip belt on backpack_walk. The old pictures are in git history.

0.33.7 (2026-12-25): the nine home mobility pictures from the web replaced by our own: cat_cow, dead_bug, glute_bridge_hold, figure4_stretch, supine_hamstring, calf_stretch, childs_pose, hip_flexor_stretch, thoracic_rotation. Their five -2 pictures removed (one picture now shows start and end). goblet_squat, reverse_fly and hanging_knee_raise corrected after review. No borrowed web pictures are left.

0.33.8 (2026-12-25): all 51 pictures in the new style redrawn with a more natural, slim figure (user's choice). Poses unchanged; camera a little higher on db_bench and incline_db_press; some helper highlights removed where they outshone the main muscle.

0.34.0 (2026-12-25): 58 pictures with the new figure (slim man, muscle groups under clear skin; transparent, 500 px) from commit 904c512 on the `pictures` branch: 51 redrawn, 7 new. Every exercise in SK4, RC4 and HM2 has one. The paused gym program (FW4) and other extras still have the older style.

0.35.0 (2026-12-26): the last 31 pictures (paused gym program and extras) with the new figure, from commit 2534323 on the `pictures` branch: 29 redrawn, 2 new (db_hip_thrust, glute_bridge). Every exercise picture now has the same style.

0.39.0 (2026-12-31): six corrected stills from commit 46ecd1b on the `pictures` branch: one_arm_row, db_bench, incline_db_press, skater_bound, goblet_squat, dead_bug. The 49 loops in the same commit are not released yet.

0.40.0 (2026-12-31): first five moving pictures (loops), for S4: skater_bound, goblet_squat, db_sl_rdl, slider_lateral_push, low_walk. Files are `<id>-loop.avif`, converted from the animated WebP in commit 46ecd1b (`pictures` branch): same 500 px, frames, times and transparency, AVIF quality 60, about a third of the size. Python: Pillow, save(..., "AVIF", save_all=True, append_images=..., duration=[...], loop=0, quality=60, speed=6). Add the id to js/loops.js.

0.40.1 (2026-12-31): the five loops are animated WebP (`<id>-loop.webp`) instead of AVIF. iPhone Safari ignores the transparency of animated AVIF (black box, jagged edges; user screenshot), desktop Chromium does not show the problem. Made from the files in 46ecd1b with Pillow: quality=60, alpha_quality=40, method=4; about 40 percent smaller than the originals.

0.40.2 (2026-12-31, user idea): the five loops without transparency, on the dark picture background #1A1D22: `<id>-loop-dark.avif`, about 50 kB each instead of 290. Made from 46ecd1b with Pillow: composite each frame on (26,29,34), save as AVIF, quality=75, speed=6. In light mode the loop shows in a dark box. If --alt in css/c2.css (dark) changes, convert again.

0.41.0 (2026-12-31): all 49 loops from 46ecd1b (2 MB together), made the same way. The phone stores all of them ahead. The loop opens the guide, the still stays at the bottom.

0.42.0 (2027-01-01): Morning Flow (11 stills, 10 loops, commit 03643ba) and the 31 Dec set (12 stills, 22 loops, one loop2, commit 91ff031), delivered ready converted. `<id>-loop2-dark.avif` = second angle, listed in LOOPS2 in js/loops.js.

0.44.1 (2027-01-02): face_pull loop2 (hands), scap_pull_up (still and loop), new pull_up loop, from 214c397.
