// How-to content for the info sheet (F3), from the user's "Exercise How-Tos" PDF (2026-11-19).
// Keyed by exercise id. Images (optional): img/<id>-1.webp and img/<id>-2.webp; missing images are skipped.
export const GUIDES = {
 "db_bench": {
  "cue": "Shoulder blades pinched back and down. Lower to chest level, press up over your shoulders. Feet planted.",
  "steps": [
   "Lie on a flat bench with feet flat on the floor. Start with the dumbbells at chest level.",
   "Pinch your shoulder blades together and down, and keep them there.",
   "Press up until your arms are straight over your shoulders.",
   "Lower over about 2 s, elbows roughly 45-60 degrees from your torso, until the dumbbells sit at chest level."
  ],
  "mistakes": "flaring elbows out to 90 degrees; bouncing at the bottom; lifting your hips off the bench"
 },
 "seated_row": {
  "cue": "Sit tall, pull towards lower ribs, squeeze shoulder blades. No leaning or jerking.",
  "steps": [
   "Low pulley with a neutral-grip handle. Sit with feet on the platform and knees slightly bent.",
   "Start with arms straight and torso upright.",
   "Pull the handle to your lower ribs, elbows passing your torso. Pause for a second.",
   "Return slowly until your shoulders stretch forward, without rounding your back."
  ],
  "mistakes": "rocking your torso to move the weight; shrugging; letting the stack yank your shoulders forward"
 },
 "db_shoulder_press": {
  "cue": "Dumbbells at shoulder height. Press up without arching your lower back.",
  "steps": [
   "Sit with the bench upright (or stand). Hold the dumbbells at ear level, palms forward or neutral.",
   "Brace your core and keep ribs down.",
   "Press up until your arms are straight, without banging the dumbbells together.",
   "Lower back to ear level over 2 s."
  ],
  "mistakes": "leaning back and arching; dumbbells drifting out in front; lowering too fast"
 },
 "cable_lateral": {
  "cue": "Elbow leads, slight bend in the arm. Raise to shoulder height, lower slowly. No swinging. (Per side.)",
  "steps": [
   "Low pulley, handle in the hand farthest from the stack. Stand side-on, a step away, with the cable crossing in front of you.",
   "Lean very slightly away and brace your core.",
   "Raise your arm out to the side to shoulder height, leading with the elbow.",
   "Lower over 2-3 s without letting the stack touch down. Finish all reps, then switch sides."
  ],
  "mistakes": "shrugging; swinging your torso; raising above shoulder height; weight too heavy"
 },
 "triceps_pushdown": {
  "cue": "Elbows pinned to your sides. Push down to straight arms, return slowly.",
  "steps": [
   "High pulley with a rope or straight bar. Stand close with a slight forward lean.",
   "Pin your elbows to your sides, forearms starting about parallel to the floor.",
   "Push down until your arms are straight and squeeze your triceps.",
   "Return slowly until your forearms are parallel again."
  ],
  "mistakes": "elbows drifting forward; leaning over the bar to push; letting the stack bounce"
 },
 "face_pull": {
  "cue": "Rope at face height, thumbs toward you. Pull toward your eyes, elbows high, and end with your hands beside your ears.",
  "steps": [
   "Attachment: the rope (two ends with knobs), pulley at face height. No rope: a resistance band around the post, held the same way. A straight bar or one single handle doesn't work, because the hands must be able to come apart.",
   "Grip: one end in each hand, knobs by the thumbs and index fingers. Palms face each other, thumbs up and tilted toward you, the rope leaving the hand on the little-finger side.",
   "Step back until your arms are straight. Stand tall, ribs down.",
   "Pull toward your eyes and pull the ends apart. Elbows stay at shoulder height. At the end the hands are beside the ears, thumbs pointing behind you.",
   "Squeeze the shoulder blades for 1 s and return slowly."
  ],
  "mistakes": "thumbs toward the machine; elbows dropping; hands ending together under the chin (that is a row); leaning back to pull"
 },
 "goblet_squat": {
  "cue": "Dumbbell at your chest, elbows inside your knees. Sit down between your hips, chest tall.",
  "steps": [
   "Hold one dumbbell vertically against your chest. Feet slightly wider than shoulders, toes turned out a little.",
   "Brace your core, then sit straight down until your thighs are at least parallel.",
   "Keep your heels flat and push your knees out over your toes.",
   "Drive up through your whole foot."
  ],
  "mistakes": "heels lifting; knees caving in; chest dropping and upper back rounding"
 },
 "db_rdl": {
  "cue": "Soft knees, push hips back, dumbbells slide down your thighs. Flat back, feel the hamstrings stretch.",
  "steps": [
   "Stand with a dumbbell in each hand in front of your thighs. Feet hip-width, knees slightly bent and fixed there.",
   "Push your hips back and let the dumbbells slide down your legs.",
   "Lower until you feel a strong hamstring stretch, usually around mid-shin, back flat.",
   "Drive your hips forward to stand tall."
  ],
  "mistakes": "turning it into a squat; rounding your back; dumbbells drifting away from your legs"
 },
 "db_split_squat": {
  "cue": "Long stance, torso upright. Drop the back knee straight down, drive through the front heel. (Per leg.)",
  "steps": [
   "Dumbbells at your sides. Take a long step forward, feet still hip-width apart for balance.",
   "Lower straight down until your back knee is just above the floor.",
   "Front shin stays roughly vertical and the front heel stays planted.",
   "Push up through the front foot. Finish all reps, then switch legs."
  ],
  "mistakes": "stance too short; leaning forward; feet in one line so you wobble"
 },
 "calf_raise": {
  "cue": "Rise high onto your toes, pause, lower slowly all the way.",
  "steps": [
   "Set up on the machine with the balls of your feet on the platform and heels hanging off.",
   "Lower your heels until you feel a deep calf stretch.",
   "Rise as high as you can onto your toes and pause for a second.",
   "Lower slowly over 2-3 s."
  ],
  "mistakes": "bouncing out of the bottom; short range of motion; bending your knees"
 },
 "hanging_knee_raise": {
  "cue": "Hang with shoulders down. Curl your knees towards your chest by tilting your pelvis, lower slowly.",
  "steps": [
   "Hang from the bar with straight arms, shoulders pulled slightly down.",
   "Raise your knees to hip height or higher, tilting your pelvis up so your lower back rounds slightly.",
   "Pause for a second.",
   "Lower slowly without swinging."
  ],
  "mistakes": "swinging for momentum; lifting only the legs with no pelvic tilt; dropping down fast"
 },
 "pull_up": {
  "cue": "Shoulder blades down first, then bend the arms. Drive the elbows down to your ribs, chest to the bar. Lower slowly.",
  "steps": [
   "Overhand grip just outside shoulder width. Hang with straight arms.",
   "Pull the shoulder blades down before the elbows bend. Think of the hands as hooks, no harder grip than needed.",
   "Drive the elbows down toward your ribs until the chin is over the bar, chest leading.",
   "Lower over 2-3 s to straight arms, and set the shoulder blades again before the next rep."
  ],
  "mistakes": "starting with the arms; shrugging up to the ears; rolling the shoulders forward at the top; kipping; half reps"
 },
 "incline_db_press": {
  "cue": "Bench at 30 degrees. Press up, lower to your upper chest with elbows tucked slightly.",
  "steps": [
   "Set the bench to a low incline, about 30 degrees.",
   "Shoulder blades pinched back and down. Start with the dumbbells at upper chest.",
   "Press up until your arms are straight.",
   "Lower over 2 s with elbows about 45-60 degrees from your torso."
  ],
  "mistakes": "bench too steep, which turns it into a shoulder press; elbows flaring wide; shoulders rising off the bench"
 },
 "one_arm_row": {
  "cue": "Flat back. Pull the shoulder blade back, then the elbow toward your back pocket. Forearm hangs straight down. (Per side.)",
  "steps": [
   "One knee and the same-side hand on a bench, other foot on the floor, back flat.",
   "Let the dumbbell hang with a straight arm.",
   "Pull the shoulder blade back first, then the elbow up and back. The dumbbell ends beside your waist. Pause 1 s.",
   "Lower over 2 s to a full stretch. Finish all reps, then switch sides."
  ],
  "mistakes": "swinging the dumbbell back with the forearm; twisting the torso; so heavy that the arm does the work"
 },
 "reverse_fly": {
  "cue": "Chest on the pad, soft elbows. Sweep arms out and back to shoulder height, squeeze, return slowly.",
  "steps": [
   "Machine: seat height so the handles sit at shoulder height, chest against the pad. Cable: pulleys at shoulder height, cables crossed, slight forward hinge.",
   "Keep a soft bend in your elbows.",
   "Sweep your arms out and back, leading with the elbows, until they are level with your shoulders.",
   "Pause for a second, then return over 2-3 s."
  ],
  "mistakes": "pulling too far back past your torso; shrugging; swinging or lifting your chest off the pad"
 },
 "lateral_raise": {
  "cue": "Slight bend in elbows. Raise to shoulder height, lower slowly. No swinging.",
  "steps": [
   "Stand with a dumbbell in each hand, slight forward lean.",
   "Raise your arms out to the sides, leading with the elbows, until they reach shoulder height.",
   "Lower over 2-3 s."
  ],
  "mistakes": "swinging with your hips; shrugging; going too heavy and raising above shoulder height"
 },
 "cable_curl": {
  "cue": "Elbows still at your sides. Curl up, lower slowly.",
  "steps": [
   "Low pulley with a straight or EZ bar. Stand tall, underhand grip about shoulder width.",
   "Keep your elbows pinned at your sides.",
   "Curl until your forearms are close to vertical.",
   "Lower slowly without letting the stack touch down."
  ],
  "mistakes": "swinging your torso; elbows drifting forward; dropping the weight quickly"
 },
 "dips": {
  "cue": "Shoulders down, lean slightly forward. Lower until upper arms are about parallel, press back up.",
  "steps": [
   "Support yourself on the parallel bars with straight arms, shoulders away from your ears.",
   "Lower under control until your upper arms are about parallel to the floor.",
   "Press back up until your arms are straight.",
   "Stop lowering earlier if your shoulders complain."
  ],
  "mistakes": "dropping too deep; elbows flaring wide; swinging your legs or shrugging"
 },
 "deadlift": {
  "cue": "Bar over mid-foot, flat back. Push the floor away, hips and knees lock together. Control the lowering.",
  "steps": [
   "Stand with the bar over your mid-foot, feet hip-width.",
   "Hinge down and grip just outside your legs. Chest up, shoulders slightly in front of the bar, core braced.",
   "Push the floor away, keeping the bar close to your legs.",
   "Stand tall with hips and knees locking out together.",
   "Lower by pushing your hips back first, then bending your knees once the bar passes them."
  ],
  "mistakes": "rounding your lower back; jerking the bar off the floor; bar drifting away from your legs; leaning back at the top"
 },
 "db_bulgarian": {
  "cue": "Rear foot on a bench. Drop straight down, front heel planted, torso upright. (Per leg.)",
  "steps": [
   "Stand a long stride in front of a bench, dumbbells at your sides, rear foot resting on the bench.",
   "Lower straight down until your front thigh is about parallel.",
   "Keep your front heel flat and your front knee tracking over your toes.",
   "Drive up through the front heel. Finish all reps, then switch legs."
  ],
  "mistakes": "stance too short, so the heel lifts; leaning forward; front knee caving inwards"
 },
 "ham_curl": {
  "cue": "Adjust to fit your legs. Curl the pad up, return slowly. Hips still.",
  "steps": [
   "Adjust the machine so your knees line up with the pivot and the pad sits just above your heels.",
   "Curl the pad up as far as you can.",
   "Return slowly over 2-3 s."
  ],
  "mistakes": "hips lifting off the pad; jerking the weight; cutting the range short"
 },
 "hip_thrust": {
  "cue": "Upper back on the bench, chin tucked. Drive through your heels, squeeze glutes at the top. Don't overarch.",
  "steps": [
   "Sit on the floor with your upper back against the edge of a bench. Roll the barbell over your hips, with a pad or towel for comfort.",
   "Feet flat, about shoulder-width apart, so your shins are vertical at the top.",
   "Drive through your heels until your torso is parallel to the floor.",
   "Squeeze your glutes for a second at the top, then lower under control."
  ],
  "mistakes": "overarching your lower back; feet too far forward or back; pushing through your toes; chin lifting"
 },
 "farmers_carry": {
  "cue": "Tall posture, shoulders back and down. Short quick steps, don't lean or sway.",
  "steps": [
   "Pick up a dumbbell in each hand using a hinge, back flat. Stand tall.",
   "Walk 30 m with short, quick steps, gripping hard.",
   "Set the dumbbells down with a hinge, not by rounding your back."
  ],
  "mistakes": "shrugging; leaning to one side; looking down with a rounded upper back"
 },
 "plank": {
  "cue": "Forearms and toes, body in a straight line. Brace and breathe. Stop if your back sags.",
  "steps": [
   "Elbows under your shoulders, forearms on the floor, legs straight on your toes.",
   "Squeeze your glutes and keep your ribs down.",
   "Hold for 60 s, breathing normally.",
   "End the set when your hips start to sag."
  ],
  "mistakes": "hips sagging or piking up; holding your breath; neck dropping"
 },
 "back_squat": {
  "cue": "Bar on your upper back, brace hard. Sit down between your hips, knees out, drive up through the whole foot.",
  "steps": [
   "Set the bar in the rack at about mid-chest height. Duck under it so it rests across your upper back (not your neck), hands just outside your shoulders.",
   "Unrack, step back, feet shoulder-width with toes turned out slightly.",
   "Take a big breath, brace your core, then sit straight down until your thighs are at least parallel.",
   "Drive up, keeping your chest up and knees tracking over your toes."
  ],
  "mistakes": "knees caving in; heels lifting; chest dropping so the bar tips forward. Set the safety pins just below your lowest depth, and start with the empty bar"
 },
 "bench_press": {
  "cue": "Shoulder blades pinched down and back, feet planted. Lower to your lower chest, press up over your shoulders.",
  "steps": [
   "Lie with your eyes under the bar. Pinch your shoulder blades together and down, feet flat on the floor.",
   "Grip slightly wider than shoulder width. Unrack the bar over your shoulders.",
   "Lower with control to your lower chest, elbows about 45-60 degrees from your torso.",
   "Press up and slightly back until your arms are straight."
  ],
  "mistakes": "bouncing the bar off your chest; elbows flaring wide; lifting your hips. Use a spotter or safety arms for heavy sets"
 },
 "overhead_press": {
  "cue": "Squeeze glutes and brace. Press the bar straight up, head through at the top. Don't lean back.",
  "steps": [
   "Set the bar at upper-chest height in the rack. Grip just outside your shoulders, elbows slightly in front of the bar.",
   "Unrack, step back, feet hip-width. Squeeze your glutes and brace your core.",
   "Press the bar straight up, moving your head back and then forward through the arms as it passes your forehead.",
   "Lock out over your mid-foot, then lower back to your upper chest."
  ],
  "mistakes": "leaning back and arching your lower back; pressing the bar out in front; losing the glute squeeze"
 },
 "barbell_rdl": {
  "cue": "Soft knees, push hips back, bar slides down your thighs. Flat back, stop at the hamstring stretch.",
  "steps": [
   "Start standing with the bar at hip height (from a rack or the floor), hands just outside your legs. Feet hip-width.",
   "Soften your knees slightly and hold that angle.",
   "Push your hips back and slide the bar down your thighs until you feel a strong hamstring stretch, usually just below the knees.",
   "Drive your hips forward to stand tall."
  ],
  "mistakes": "squatting the movement; rounding your back; bar drifting away from your legs"
 },
 "trap_bar_deadlift": {
  "cue": "Stand in the middle of the bar, chest up, push the floor away. Lock hips and knees together at the top.",
  "steps": [
   "Stand inside the hexagon with feet hip-width, mid-foot in line with the handles.",
   "Hinge down and grip the handles. Chest up, back flat, core braced.",
   "Push the floor away and stand tall, locking hips and knees out together.",
   "Lower by pushing your hips back, then bending your knees."
  ],
  "mistakes": "rounding your lower back; jerking the bar off the floor; leaning back at the top"
 },
 "chin_up": {
  "cue": "Underhand grip, shoulders down. Pull your chest to the bar, lower to a full hang.",
  "steps": [
   "Underhand grip, hands shoulder-width. Hang with straight arms and shoulders pulled slightly down.",
   "Pull your chin over the bar, driving elbows down and in.",
   "Lower over 2-3 s to a full hang."
  ],
  "mistakes": "kipping; half reps; shrugging up. This usually feels easier than a pull-up and works the biceps more"
 },
 "weighted_pull_up": {
  "cue": "Same strict pull-up, with load hanging from you. Controlled reps only.",
  "steps": [
   "Hold a dumbbell between your feet or use a dip belt. Start only once you can do 3 sets of 8 clean bodyweight reps.",
   "Hang from the bar with straight arms and shoulders down.",
   "Pull your chin over the bar, then lower over 2-3 s."
  ],
  "mistakes": "swinging because of the added load; adding too much weight; stopping short of a full hang. Start with 2.5-5 kg"
 },
 "weighted_dips": {
  "cue": "Shoulders down, lean slightly forward. Lower until upper arms are parallel, press up.",
  "steps": [
   "Hold a dumbbell between your feet or use a dip belt. Start only once you can do 3 sets of 8 clean bodyweight reps.",
   "Support yourself on the bars with straight arms.",
   "Lower under control until your upper arms are parallel to the floor.",
   "Press back up to straight arms."
  ],
  "mistakes": "going deeper than your shoulders are comfortable with; swinging; flaring elbows wide"
 },
 "push_up": {
  "cue": "Hands under shoulders, body in one straight line. Lower your chest to the floor, press up.",
  "steps": [
   "Hands slightly wider than shoulders, arms straight, body in a straight line from head to heels.",
   "Squeeze your glutes and brace your core.",
   "Lower until your chest is just above the floor, elbows about 45 degrees from your torso.",
   "Press back up. Elevate your hands on a bar or bench to make it easier."
  ],
  "mistakes": "hips sagging; head dropping forward; elbows flaring straight out"
 },
 "inverted_row": {
  "cue": "Body in a straight line, pull your chest to the bar. Squeeze shoulder blades together.",
  "steps": [
   "Set a bar at about waist height in the rack or rig. Lie under it and grip slightly wider than shoulders.",
   "Heels on the floor, body straight from head to heels, arms straight.",
   "Pull your chest to the bar, squeezing your shoulder blades.",
   "Lower with control. Bend your knees to make it easier, or raise your feet to make it harder."
  ],
  "mistakes": "hips sagging; pulling with your neck and shoulders; short range of motion"
 },
 "ab_wheel": {
  "cue": "Ribs down, glutes squeezed. Roll out only as far as your back stays flat, then pull back.",
  "steps": [
   "Kneel with the wheel under your shoulders. Round your upper back slightly and tuck your pelvis.",
   "Roll the wheel forward slowly, keeping your core tight.",
   "Stop before your lower back starts to arch.",
   "Pull back by crunching your abs, not by pushing your hips back."
  ],
  "mistakes": "lower back sagging; rolling out too far too soon; hips piking up. Start with short rolls"
 },
 "back_extension": {
  "cue": "Hips fixed on the pad, spine long. Lift until your body is in a straight line, don't overarch.",
  "steps": [
   "Set the pad at hip level so you can fold at the hips. Feet anchored.",
   "Cross your arms on your chest or hold a plate.",
   "Lower under control until you feel a hamstring stretch, back flat.",
   "Raise until your body forms a straight line from head to heels."
  ],
  "mistakes": "swinging up with momentum; hyperextending at the top; rounding your back at the bottom"
 },
 "cable_fly": {
  "cue": "Slight bend in the elbows, hug an imaginary tree. Squeeze your chest at the front, return slowly.",
  "steps": [
   "Set both pulleys at about chest height. Stand in the middle with a handle in each hand and a staggered stance.",
   "Lean slightly forward with a soft bend in your elbows, keeping that bend fixed.",
   "Bring your hands together in a wide arc in front of your chest.",
   "Return slowly until you feel a stretch across your chest."
  ],
  "mistakes": "bending and straightening the elbows like a press; going too heavy; shoulders rolling forward"
 },
 "one_arm_cable_row": {
  "cue": "Sit tall, pull towards your hip, elbow past your torso. No twisting. (Per side.)",
  "steps": [
   "Low pulley with a single handle. Sit or kneel facing the stack, torso upright.",
   "Start with your arm straight and shoulder slightly forward.",
   "Pull the handle towards your hip, elbow passing your torso.",
   "Return slowly. Finish all reps, then switch sides."
  ],
  "mistakes": "rotating your torso; shrugging; letting the stack pull your shoulder forward"
 },
 "overhead_triceps_ext": {
  "cue": "Elbows pointing forward and close to your head. Straighten your arms overhead, return slowly.",
  "steps": [
   "Pulley at about shoulder height or higher with a rope. Turn away from the stack and hold the rope behind your head.",
   "Take a staggered stance with a slight forward lean, elbows close to your head.",
   "Straighten your arms forward and up, keeping your upper arms still.",
   "Return slowly until you feel a triceps stretch."
  ],
  "mistakes": "elbows flaring out; using your shoulders to throw the weight; arching your lower back"
 },
 "incline_db_curl": {
  "cue": "Bench at 45-60 degrees, arms hanging back. Curl up without moving your elbows, lower slowly.",
  "steps": [
   "Set the bench at about 45-60 degrees and sit back with a dumbbell in each hand, arms hanging straight.",
   "Keep your upper arms still and curl the dumbbells up, palms turning up.",
   "Squeeze at the top, then lower slowly to a full stretch."
  ],
  "mistakes": "elbows swinging forward; shoulders rolling forward; dropping the weights. Go lighter than you think, since the stretch makes it harder"
 },
 "hammer_curl": {
  "cue": "Palms facing each other, elbows at your sides. Curl up, lower slowly.",
  "steps": [
   "Stand with a dumbbell in each hand, palms facing your thighs.",
   "Keep your elbows pinned and curl the dumbbells up with palms staying neutral.",
   "Lower slowly to straight arms."
  ],
  "mistakes": "swinging your torso; elbows drifting forward; going too heavy"
 },
 "cable_pull_through": {
  "cue": "Face away from the stack, push hips back, then snap them forward. Squeeze glutes at the top.",
  "steps": [
   "Low pulley with a rope. Face away from the stack, rope between your legs, and step forward until there is tension.",
   "Feet slightly wider than hip-width, soft knees.",
   "Push your hips back as the rope passes between your legs, back flat.",
   "Drive your hips forward and squeeze your glutes. The arms stay straight, as hooks."
  ],
  "mistakes": "squatting it; rounding your back; pulling with your arms; leaning back at the top"
 },
 "cable_crunch": {
  "cue": "Kneel, hold the rope by your head. Curl your ribs towards your hips. Don't sit back on your heels.",
  "steps": [
   "High pulley with a rope. Kneel facing the stack and hold the rope at the sides of your head.",
   "Hinge slightly at the hips to start with.",
   "Curl your ribs down towards your hips, rounding your spine.",
   "Return slowly, keeping the tension on your abs."
  ],
  "mistakes": "pulling with your arms; pushing your hips back instead of curling; using too much weight"
 },
 "pallof_press": {
  "cue": "Stand side-on to the cable, both hands on the handle. Press it straight out and resist the rotation. (Per side.)",
  "steps": [
   "Pulley at chest height with a single handle. Stand side-on, feet shoulder-width, both hands around the handle at your chest.",
   "Brace your core and press the handle straight out in front of you.",
   "Hold for 1-2 s, resisting the pull to rotate.",
   "Bring it back to your chest. Finish all reps, then switch sides."
  ],
  "mistakes": "twisting towards the stack; leaning away; holding your breath"
 },
 "db_reverse_lunge": {
  "cue": "Step back, drop the back knee straight down, drive through the front heel. (Per leg.)",
  "steps": [
   "Stand tall with a dumbbell in each hand.",
   "Step one foot back and lower until the back knee is just above the floor, front shin roughly vertical.",
   "Push through the front heel to return to standing.",
   "Alternate legs, or finish all reps on one side then switch."
  ],
  "mistakes": "stepping back too short; leaning forward; front knee caving in"
 },
 "db_step_up": {
  "cue": "Whole foot on the box. Drive through the front heel, don't push off the back foot. (Per leg.)",
  "steps": [
   "Use a box or bench at about knee height, dumbbells at your sides.",
   "Place your whole foot on the box.",
   "Drive through that heel to stand up fully, then lower slowly.",
   "Finish all reps on one leg, then switch."
  ],
  "mistakes": "pushing off the back leg; box too high; leaning forward"
 },
 "prone_leg_curl": {
  "cue": "Face down, hips pressed into the bench, abs braced. Curl one heel to your glute, lower slowly. (Per leg.)",
  "steps": [
   "Set the cable pulley at its lowest point and strap the ankle cuff on one ankle. Place the bench so the cable pulls straight along the line of your leg.",
   "Lie face down with your knees just past the end of the bench edge. Grip the bench ahead of you and press your hips down.",
   "Curl your heel toward your glute over about 2 s. Stop before your hips lift or your lower back arches.",
   "Lower slowly over about 3 s until the leg is almost straight. Finish all reps on one leg, then switch."
  ],
  "mistakes": "arching the lower back and lifting the hips to swing the weight up; going too heavy and dropping the weight on the way down; grinding out the last reps through a pinch near the top of the hamstring (stop the set there and lower the weight next time)"
 },
 "single_leg_balance": {
  "cue": "Stand on one leg on the balance plate, knee soft, hips level. Stay quiet and still. (Per leg.)",
  "steps": [
   "Place the plate near a rail or rack you can touch if needed.",
   "Step onto the middle with one foot, knee slightly bent, like the glide position.",
   "Hold for 30 s with your eyes on a fixed point.",
   "Once that's easy, close your eyes or turn your head slowly side to side."
  ],
  "mistakes": "locking the knee; hip dropping on the free-leg side; grabbing the rail at the first wobble (let small wobbles happen)"
 },
 "copenhagen_short": {
  "cue": "Side plank with your top knee on a bench and the bottom leg hanging free. Squeeze your inner thigh to hold your hips up. (Per side.)",
  "steps": [
   "Lie on your side next to a bench, forearm on the floor under your shoulder.",
   "Place the inside of your top knee on the bench.",
   "Squeeze the top leg down into the bench and lift your hips until your body is straight. The bottom leg hangs free or rests lightly on the floor.",
   "Hold for 15-20 s, lower, then switch sides."
  ],
  "mistakes": "hips sagging; rolling forward; pain on the inside of the knee (move the bench contact higher up the thigh). Stop at any sharp groin pain"
 },
 "copenhagen_long": {
  "cue": "Inside of the top ankle on a bench, top leg straight, bottom leg hanging free. Lift the hips until the body is one straight line. (Per side.)",
  "steps": [
   "Set up as for the short lever, but place the inside of your top ankle on the bench.",
   "Lift your hips until your body is straight from head to foot.",
   "Hold for 10-20 s, or lift the bottom leg up to the bench and lower it slowly for reps."
  ],
  "mistakes": "hips sagging; ankle slipping off the bench"
 },
 "cable_hip_abduction": {
  "cue": "Stand side-on to a low pulley with the cuff on your far ankle. Lift that leg out sideways, toes pointing forward. (Per side.)",
  "steps": [
   "Low pulley with an ankle cuff on the leg furthest from the stack. Hold the frame for balance.",
   "Stand tall with the working leg slightly in front of the standing leg.",
   "Lift the working leg out to the side, about 30-40 degrees, leading with the heel.",
   "Lower slowly. Finish all reps, then switch sides."
  ],
  "mistakes": "leaning the torso away; turning the toes up; swinging the leg with momentum"
 },
 "side_plank": {
  "cue": "Elbow under your shoulder, body in one straight line, hips high. Breathe. (Per side.)",
  "steps": [
   "Lie on your side, elbow under your shoulder, feet stacked or staggered.",
   "Lift your hips until your body is straight from head to heels.",
   "Hold for 30-45 s, then switch sides."
  ],
  "mistakes": "hips sagging or piking; shoulder drifting away from the elbow; holding your breath"
 },
 "tibialis_raise": {
  "cue": "Back against a wall, heels about 30 cm out. Lift your toes as high as you can, lower slowly.",
  "steps": [
   "Lean your back against a wall with your feet together, heels about 30 cm from the wall.",
   "Keep your legs straight and lift your toes and the front of your feet towards your shins.",
   "Pause, then lower slowly without slapping the floor.",
   "To make it harder, step the heels further from the wall."
  ],
  "mistakes": "bending the knees; bouncing; going so fast that the shins cramp"
 },
 "skater_bound": {
  "cue": "Push off sideways from one leg, land soft on the other and hold the skating position for 2 s. (Per side.)",
  "steps": [
   "Stand on your right leg in a slight crouch, left foot off the floor.",
   "Push off sideways to the left and swing your arms across.",
   "Land on your left leg, knee bent and over your toes, hips back. Hold still for 2 s.",
   "Push back to the right. One push each way is one rep per side. Start with short jumps."
  ],
  "mistakes": "knee caving in on landing; landing stiff-legged; jumping longer than you can control. Stop the set when the landings get sloppy",
  "extra": [
   [
    "Space",
    "the bounds go back and forth over the same two spots, they don't travel. Hops of 70-80 cm between two markers, landing without a sound, so a clear strip about 2 m wide and 1 m deep works. Videos with 3 m jumps are the advanced version. The hold on landing matters more than the distance."
   ],
   [
    "No room at all?",
    "Use Lateral Step-Up (in the exercise swap list)."
   ]
  ]
 },
 "slider_lateral_push": {
  "cue": "Sit into the standing leg, push the slider foot straight out sideways, then pull it back. Like a skating push. (Per side.)",
  "steps": [
   "Stand on a smooth floor with one foot on a slider or a towel.",
   "Bend your standing knee into the skating crouch, chest slightly forward.",
   "Push the slider foot out sideways with the inside of the foot until the leg is almost straight.",
   "Pull it back under you, staying low. Finish all reps, then switch. On a slideboard, glide side to side for 45 s instead."
  ],
  "mistakes": "standing up between pushes; pushing backwards instead of sideways; standing knee caving in"
 },
 "low_walk": {
  "cue": "Skating crouch, back flat, hands behind your back. Take slow steps without rising. Count steps, not distance.",
  "steps": [
   "Sink into the skating position: knees well bent, chest leaning forward, back flat.",
   "Clasp your hands behind your back.",
   "Take 20 slow steps. Walk 8-10 m, turn around in the crouch and come back if the space is short. Keep your head at the same height.",
   "Stand up and shake the legs out."
  ],
  "mistakes": "rising up with each step; rounding the back; rushing the steps; dragging the toes. No room at all? Use Skating Crouch Hold (in the exercise swap list)",
  "extra": [
   [
    "Space and shoes",
    "a short lane is enough. Lift each foot a few centimetres and place it down softly. Dragging the toes along the floor wears out shoes fast, so use old shoes if it keeps happening."
   ]
  ]
 },
 "db_sl_rdl": {
  "cue": "Stand on one leg, push your hips back and tip forward with a flat back. Dumbbell in the opposite hand. (Per leg.)",
  "steps": [
   "Stand on your right leg, holding a dumbbell in your left hand, knee slightly bent.",
   "Push your hips back and tip your torso forward while the left leg reaches back.",
   "Lower until you feel a hamstring stretch, hips level.",
   "Drive your hips forward to stand tall. Finish all reps, then switch."
  ],
  "mistakes": "hips opening up to the side; rounding the back; touching down with the back foot (a light touch is fine early on)"
 },
 "cardio_4x4": {
  "cue": "Hard reps at your ladder level, easy parts really easy. The first rep should feel too easy; keep the same pace on every rep.",
  "steps": [
   "Do this right after the 5 min warm-up, before the lifts. Row the last minute of the warm-up a bit firmer.",
   "Row the hard part of your level (level 1: 1 min) at 6-7 out of 10, about the same stroke rate and split on every rep.",
   "Paddle very lightly through the easy part until your breathing settles.",
   "Repeat for your level's reps. Note the distance of each hard rep.",
   "Every rep at an even pace and the last no harder than the target: next time, move up a level (see the Cardio ladder in the program).",
   "On the SkiErg, the same ladder applies: hinge at the hips and drive the handles down with your trunk, not just your arms."
  ],
  "mistakes": "sprinting the first rep; pulling with the arms instead of driving with the legs; doing it the day after a leg session or ice day; picking the assault bike before level 3"
 },
 "cardio_z2": {
  "cue": "Easy and steady. You can talk in full sentences and breathe through your nose.",
  "steps": [
   "Pick the rower, SkiErg or an upright bike (not the assault bike). The bike is easier on the legs before an ice day.",
   "Settle into an easy pace within the first 5 min.",
   "Hold it for the planned time. Slow down if you can't keep breathing through your nose."
  ],
  "mistakes": "drifting into moderate effort; going harder each session to beat the last; skipping it because it feels too easy"
 },
 "skating_tour": {
  "cue": "Log the time, distance and pack weight afterwards. Eat and drink every 30-45 min on tours longer than 2 h.",
  "steps": [
   "Build tour length gradually, about 20-30 min more per tour while it feels good.",
   "On tours longer than 2 h, eat and drink every 30-45 min.",
   "Use the poles, but skate some easy stretches without leaning on them.",
   "A long ice day counts as a hard leg session: after more than 2 h, the next gym session is S1 or S3."
  ],
  "mistakes": "a high, top-heavy pack; going much longer than last time"
 },
 "hike": {
  "cue": "Long and easy, with the touring pack if you like. Log the time, distance and pack weight afterwards.",
  "steps": [
   "Walk 60-120 min at a pace where you can talk in full sentences.",
   "Pack snug and light: heaviest items low and close to your back, hip belt taking the weight."
  ],
  "mistakes": "a pack riding high on the shoulders; a loose hip belt"
 },
 "backpack_walk": {
  "cue": "Treadmill at 6-10 % incline with your touring pack. Pack snug, hip belt tight, heaviest items low and close to your back.",
  "steps": [
   "Load the touring pack to 5-8 kg, with the heaviest items low and against your back.",
   "Tighten the hip belt so it carries most of the weight, then the shoulder straps.",
   "Walk at an easy pace on a 6-10 % incline for 30-40 min without holding the rails.",
   "Note any back ache and where it is."
  ],
  "mistakes": "a pack riding high on the shoulders; a loose hip belt; holding the handrails"
 },
 "bfr_leg_extension": {
  "cue": "BFR cuffs at the top of both thighs, very light weight, 30-15-15-15 reps with 30 s rest. Optional, from week 6.",
  "steps": [
   "Fit proper BFR cuffs or bands high on the thighs, snug but not painful (about 7 of 10 tightness on elastic bands).",
   "Set the leg extension at about 20-30 % of what you could lift for one rep.",
   "Do 30 reps, rest 30 s, then 15, 15 and 15 reps.",
   "Remove the cuffs straight after the last set."
  ],
  "mistakes": "cuffs too tight (numbness, tingling or colour change means stop and loosen); using heavy weights; DIY tourniquets. Skip it, and ask a doctor first, if you have a history of blood clots, high blood pressure or circulation problems"
 },
 "straight_arm_pulldown": {
  "cue": "Face a high pulley, arms almost straight. Pull the bar down to your thighs with your lats, like a double-pole push.",
  "steps": [
   "High pulley with a straight bar or rope. Stand an arm's length away, slight hip hinge, arms reaching up and forward.",
   "Keep a soft bend in the elbows and pull the bar down in an arc to your thighs.",
   "Squeeze your lats and brace your trunk at the bottom.",
   "Let the bar rise slowly until you feel a stretch under your armpits."
  ],
  "mistakes": "bending the elbows into a pushdown; shrugging; rocking the whole body to move the weight",
  "extra": [
   [
    "Feeling it in the triceps instead of the lats?",
    "That is the most common problem, and it means the elbows are bending or the weight is too heavy. Lighter weight first: a stack that is too heavy turns the move into a pushdown. Lock the elbow angle (slightly bent) and keep it the same all the way down; the hands travel in an arc, the elbows don't bend further. Start with the bar above your forehead, hinge forward about 30 degrees, and think \"push the bar toward your hips\" while pulling your upper arms down and back to your sides. At the bottom, pause 1 s and feel the muscles under your armpits tighten (put a hand there on a light set to check). Slow return, 3 s up, to the stretch under the armpits; if you feel nothing there, reduce the weight further. A rope or straight bar are both fine; a rope lets you finish with the hands beside your thighs, which often helps."
   ]
  ]
 },
 "db_lateral_lunge": {
  "cue": "Big step out to the side, sit back into that hip, other leg straight. Push back to the middle. Alternative to Slider Lateral Push. (Per side.)",
  "steps": [
   "Stand tall, feet together, a dumbbell in each hand at your sides (or one held at your chest).",
   "Step one foot wide out to the side, toes pointing forward or slightly out.",
   "Push your hips back and bend that knee until the thigh is near parallel, the other leg straight. Keep your chest up.",
   "Push off the bent leg back to the start. Finish all reps, then switch sides."
  ],
  "mistakes": "knee caving in or shooting past the toes; rounding the back; stepping too short to sit back into the hip"
 },
 "glute_bridge": {
  "cue": "Chest on the pad, back flat. Push the plate back through your heel, squeeze your glute, return slowly. (Per leg.)",
  "steps": [
   "Adjust the pad so your back is flat and your working knee starts bent about 90 degrees.",
   "Place your whole foot on the plate and brace your abs.",
   "Push back through the heel until the leg is almost straight, and squeeze for a second.",
   "Return over 2-3 s without letting the stack touch. Finish all reps, then switch legs."
  ],
  "mistakes": "arching your lower back to get further; twisting the hips open; locking the knee; pushing with the toes"
 },
 "db_hip_thrust": {
  "cue": "One dumbbell across your hip crease, upper back on the bench. Drive through your heels, squeeze your glutes at the top, chin tucked.",
  "steps": [
   "Sit with your upper back against the edge of a bench, one dumbbell across your hip crease, a towel under it if it presses.",
   "Feet flat, about hip-width, so your shins are vertical at the top.",
   "Hold the dumbbell with both hands and lift until shoulders, hips and knees form a straight line, chin tucked.",
   "Pause for a second, lower slowly."
  ],
  "mistakes": "arching your lower back at the top; pushing through the toes; looking at the ceiling"
 },
 "ball_leg_curl": {
  "cue": "Lie on your back, heels on the ball, hips up in a straight line. Curl the ball in with your heels, then roll it out slowly. Shoulders stay on the floor.",
  "steps": [
   "Lie on your back with your arms out to the sides, palms down, heels on top of a stability ball.",
   "Squeeze your glutes and lift your hips until your body is straight from shoulders to heels.",
   "Keep your hips up and pull the ball towards you by bending your knees, until your feet are flat on the ball.",
   "Roll it back out over about 3 s, hips still up. Once easy, do it one leg at a time. With sliders, the same move works on a smooth floor."
  ],
  "mistakes": "hips dropping as the ball rolls in; arching the lower back; rushing the way out. Stop at any pull near the top of the hamstring"
 },
 "seated_leg_curl": {
  "cue": "Sit with the thigh pad locking your legs down and your back against the pad. Curl your heels under the seat, return slowly. Alternative to Stability Ball Leg Curl.",
  "steps": [
   "Set the back pad so your knees line up with the machine's pivot, and the lower pad sits just above your heels.",
   "Lower the thigh pad until it holds your legs firmly.",
   "Curl your heels down and back under the seat over about 2 s.",
   "Let the pad return slowly until your legs are almost straight."
  ],
  "mistakes": "lifting the hips off the seat; letting the weight drop back; going so heavy that the lower back takes over"
 },
 "band_ext_rotation": {
  "cue": "Elbow pinned to your side, bent 90 degrees. Rotate your forearm out against the band, return slowly. (Per side.)",
  "steps": [
   "Anchor a light band at elbow height. Stand side-on so the band crosses in front of your body to the hand furthest from the anchor.",
   "Hold the band with your elbow bent 90 degrees and pinned to your side. A rolled towel between elbow and ribs helps.",
   "Rotate your forearm outwards, away from your body, as far as is comfortable without the elbow leaving your side.",
   "Return slowly over 2-3 s. Finish all reps, then switch sides."
  ],
  "mistakes": "elbow drifting away from the body; leaning the torso to fake the range; using a band so strong that the shoulder shrugs",
  "extra": [
   [
    "Which band",
    "a flat resistance band (Theraband style, about 1.5-2 m long, 10-15 cm wide) or a thin tube band with handles, in the lightest strength the gym has (usually labelled light or extra light; colours differ between brands). Not the thick loop bands by the pull-up rig, which are far too strong. The right band lets you do 15 slow reps with the last few still feeling easy."
   ]
  ]
 },
 "dead_hang": {
  "cue": "Hang from the bar with straight arms, shoulders gently active, feet off the floor. Breathe and relax.",
  "steps": [
   "Grip the bar shoulder-width, overhand.",
   "Lift your feet so you hang with straight arms. Keep your shoulders slightly pulled down, not up by your ears.",
   "Hold for 20-30 s, breathing calmly.",
   "Step down before your grip fails. A box under your feet lets you take some weight if needed."
  ],
  "mistakes": "shoulders shrugged into the ears; swinging; dropping off when the grip suddenly fails"
 },
 "hip_flexor_stretch": {
  "cue": "Kneel on one knee, squeeze that side's glute and tuck your pelvis. Shift forward gently until the front of the hip stretches. (Per side.)",
  "steps": [
   "Kneel on a mat with one knee down and the other foot flat in front, both knees bent about 90 degrees.",
   "Squeeze the glute of the kneeling leg and tilt your pelvis under, as if tucking your tailbone.",
   "Shift your hips forward slightly until you feel a stretch at the front of the kneeling hip. Keep your torso tall.",
   "Hold for 30 s, breathing slowly, then switch sides."
  ],
  "mistakes": "arching the lower back instead of tucking; leaning forward; pushing into a sharp pull instead of a mild stretch"
 },
 "thoracic_rotation": {
  "cue": "Lie on your side, knees bent and stacked. Open the top arm across to the other side, following it with your eyes. Knees stay together. (Per side.)",
  "steps": [
   "Lie on your side with hips and knees bent 90 degrees, a pillow or foam roller under the top knee.",
   "Stretch both arms out in front of you, palms together.",
   "Lift the top arm and rotate it up and over to the other side, letting your upper back turn. Keep the knees together on the floor.",
   "Pause for a breath at the end, then return. Finish all reps, then switch sides."
  ],
  "mistakes": "knees lifting or sliding apart; forcing the arm to the floor; holding your breath"
 },
 "ankle_mobility": {
  "cue": "Foot a little way from the wall, heel down. Push the knee forward to touch the wall, straight over the toes. (Per side.)",
  "steps": [
   "Face a wall with one foot about a hand's width from it, the other foot behind for balance.",
   "Keeping the front heel on the floor, bend the knee forward until it touches the wall.",
   "Return and repeat. If it's easy, move the foot a little further back.",
   "Finish all reps, then switch sides."
  ],
  "mistakes": "heel lifting; knee caving inwards; bouncing into the end range"
 },
 "neck_iso": {
  "cue": "Hand against your head, press gently into it without moving. Front, back and both sides.",
  "steps": [
   "Sit or stand tall, chin level.",
   "Place your palm on your forehead and press your head gently into the hand, matching the force so nothing moves. Hold 15 s.",
   "Repeat with your hands behind your head, then a hand on each side.",
   "Use about a third of your strength at most."
  ],
  "mistakes": "pressing hard; holding your breath; letting the head tip or the chin poke forward. Stop at any pain, dizziness or tingling"
 },
 "wrist_curl": {
  "cue": "Forearm on your thigh or a bench, palm up, wrist just past the edge. Curl the dumbbell up with the wrist only, lower slowly.",
  "steps": [
   "Sit with your forearm resting on your thigh or a bench, palm up, hand hanging just past the edge. Use 2-3 kg.",
   "Let the dumbbell roll down towards your fingertips a little.",
   "Curl it back into your palm and lift the wrist as high as is comfortable. The forearm stays down.",
   "Lower over 2-3 s. Do both hands, one at a time or together."
  ],
  "mistakes": "lifting the forearm off the support; going heavy; jerking the weight up"
 },
 "reverse_wrist_curl": {
  "cue": "Same setup as the wrist curl, palm down. Lift the back of the hand up, lower slowly. Lighter weight.",
  "steps": [
   "Sit with your forearm on your thigh or a bench, palm down, hand past the edge. Use 1-2 kg.",
   "Let the hand drop gently.",
   "Lift the back of the hand up as far as is comfortable, forearm still down.",
   "Lower over 2-3 s."
  ],
  "mistakes": "using the same weight as the wrist curl; rotating the forearm; bending the elbow to help"
 },
 "forearm_rotation": {
  "cue": "Hold one end of a light dumbbell like a hammer, elbow bent 90 degrees at your side. Turn the palm slowly up, then down. (Per side.)",
  "steps": [
   "Hold a 2-3 kg dumbbell by one end, the weight sticking up like a hammer. Elbow bent 90 degrees and pinned to your side.",
   "Slowly turn your palm up, letting the weight tip out to the side.",
   "Turn back through upright and on to palm down.",
   "Finish all reps, then switch hands. Choke up on the handle to make it lighter."
  ],
  "mistakes": "elbow drifting away from the body; letting the weight drop fast; turning further than is comfortable"
 },
 "finger_extension": {
  "cue": "Rubber band around your fingers and thumb. Open the hand wide against the band, close slowly. Balances all the gripping.",
  "steps": [
   "Loop a rubber band (or a light finger-extension band) around all five fingertips.",
   "Spread your fingers and thumb as wide as you can against the band.",
   "Hold for a moment, then close slowly.",
   "Do both hands."
  ],
  "mistakes": "using a band so strong that the fingers cramp; rushing; bending the wrist"
 },
 "db_side_ext_rotation": {
  "cue": "Lie on your side, elbow pinned to your ribs and bent 90 degrees, a 1-2 kg dumbbell in the top hand. Rotate the forearm up towards the ceiling, lower slowly. (Per side.)",
  "steps": [
   "Lie on your side with a rolled towel between the top elbow and your ribs. Bend the elbow 90 degrees, forearm across your stomach, a 1-2 kg dumbbell in the hand.",
   "Keeping the elbow pinned to your ribs, rotate the forearm up towards the ceiling.",
   "Lower slowly over 2-3 s.",
   "Finish all reps, then roll over and do the other side."
  ],
  "mistakes": "elbow drifting away from the ribs; going heavier than 1-2 kg so the shoulder shrugs; swinging the weight up instead of rotating"
 },
 "lateral_step_up": {
  "cue": "Stand side-on to a bench. Step up with the near leg and drive up through it, lower slowly. Alternative to Skater Bound when there's no space to jump. (Per side.)",
  "steps": [
   "Stand side-on to a low bench, about knee height or lower, the near foot flat on top.",
   "Keep your weight on the near leg and push through the whole foot to stand up on the bench. The other foot only touches down lightly or hovers.",
   "Lower over 3 s until the free foot touches the floor, keeping the knee over the toes.",
   "Finish all reps, then switch sides. Add a dumbbell at your chest when 3 × 8 feels easy."
  ],
  "mistakes": "pushing off the floor foot; knee caving in; a bench so high that the hips tilt. Use a lower step if the knee hurts"
 },
 "skating_crouch_hold": {
  "cue": "Skating crouch, back flat, hands behind your back. Hold still and breathe. Alternative to Low Walk when there's no room to walk.",
  "steps": [
   "Stand with your feet about shoulder-width apart and sink into the skating position: knees well bent over the toes, chest leaning forward, back flat.",
   "Clasp your hands behind your back.",
   "Hold for 20-30 s, breathing steadily and keeping your head at the same height.",
   "Stand up and shake the legs out. If it's easy, go lower or add 5 s."
  ],
  "mistakes": "rising up as the legs tire; rounding the back; knees caving in; holding your breath. Stop the set before the form breaks"
 },
 "pull_up_negative": {
  "cue": "Get to the top of the bar with a small jump or a step, then lower yourself slowly over 4-5 s to a full hang. Last set after the strict pull-ups.",
  "steps": [
   "Stand on a box or bench under the bar, or jump up, and get your chin over the bar. Shoulders down, chest up.",
   "Lower slowly over 4-5 s, controlling the whole way, until your arms are straight.",
   "Step down and reset. Do 2-3 reps.",
   "Stop if the grip gives out or you drop fast. Keep the slow part slow."
  ],
  "mistakes": "dropping the last third; kicking or swinging; shrugging at the bottom; going for too many reps. Negatives cause a lot of soreness, so start with 1 set of 2-3. Stop at any pain in the fingers, wrist or elbow"
 },
 "cat_cow": {
  "cue": "On hands and knees, slowly round your back up, then let it sag down, breathing with each move.",
  "steps": [
   "Hands under shoulders, knees under hips.",
   "Breathe out and round your spine toward the ceiling, chin toward chest.",
   "Breathe in and let your belly sink, chest forward, look slightly up.",
   "Move slowly, about 3 s each way. Pain-free range only."
  ],
  "mistakes": "rushing; forcing the end range; locking the elbows hard"
 },
 "dead_bug": {
  "cue": "On your back, low back gently flat on the floor. Lower one arm and the opposite leg slowly, then return. (Per side.)",
  "steps": [
   "Lie on your back, arms straight up, hips and knees bent 90 degrees, shins parallel to the floor.",
   "Press your low back lightly into the mat by bracing your abs, as if zipping up tight jeans.",
   "Lower your right arm overhead and your left leg toward the floor, only as far as your back stays flat.",
   "Return, switch sides. One rep is one side."
  ],
  "mistakes": "back arching off the floor; moving fast; holding the breath. If the back arches, shorten the range or keep the arms up and move only the legs"
 },
 "glute_bridge_hold": {
  "cue": "Lift your hips, squeeze your glutes, ribs down, hold, breathe.",
  "steps": [
   "Lie on your back, knees bent, feet flat hip-width, heels about 30 cm from your hips.",
   "Push through your heels, lift your hips until knees, hips and shoulders form a straight line.",
   "Squeeze your glutes, keep your ribs down so the low back isn't arching.",
   "Hold 20 s, breathing normally, then lower slowly."
  ],
  "mistakes": "arching the lower back instead of squeezing the glutes; pushing the knees out wide or letting them fall in; feeling it mainly in the hamstrings (move the feet slightly closer)"
 },
 "figure4_stretch": {
  "cue": "On your back, ankle on opposite knee, pull the thigh toward you until you feel the upper buttock stretch. (Per side.)",
  "steps": [
   "Lie on your back, knees bent, feet flat.",
   "Cross your right ankle over your left thigh, just above the knee, right knee pointing out.",
   "Lift your left foot off the floor and hold behind your left thigh, pulling gently toward your chest.",
   "Feel the stretch in the right buttock and outer hip. Hold 30 s, breathing out slowly, then switch sides."
  ],
  "mistakes": "pulling so hard that the knee hurts (if the knee is uncomfortable, keep your foot on the floor instead of lifting it); lifting the head and tensing the neck; holding the breath"
 },
 "supine_hamstring": {
  "cue": "On your back, a towel or belt around your foot, raise the leg until you feel a pull behind the thigh. (Per side.)",
  "steps": [
   "Lie on your back, both legs straight. Loop a towel or belt around the ball of your right foot.",
   "Raise the right leg toward the ceiling, keeping the knee as straight as is comfortable. A slight bend is fine.",
   "Keep the other leg and your low back relaxed on the mat. If the other leg lifts, bend it with the foot on the floor.",
   "Hold 30 s, breathing out slowly. Switch sides."
  ],
  "mistakes": "yanking the strap; forcing the knee fully straight, so the pull moves to the back of the knee; lifting your hips; a sharp or tingling feeling down the leg means stop and ease off"
 },
 "calf_stretch": {
  "cue": "Hands on a wall, one foot back with the heel down, lean forward until you feel the calf stretch. (Per side.)",
  "steps": [
   "Stand facing a wall, hands on it. Step your right foot back about a stride.",
   "Keep your right heel down and toes pointing forward, knee straight.",
   "Lean your hips toward the wall until you feel the calf stretch. Hold 30 s.",
   "For the lower calf and Achilles, bend the back knee slightly and hold another 30 s if you like. Switch sides."
  ],
  "mistakes": "heel lifting; toes turned out; bouncing"
 },
 "childs_pose": {
  "cue": "Sit back on your heels, arms stretched forward, forehead down, breathe slowly.",
  "steps": [
   "From hands and knees, push your hips back toward your heels.",
   "Reach your arms forward on the mat, forehead down.",
   "Knees can be wide if that is more comfortable.",
   "Breathe into your lower back and sides for 45 s."
  ],
  "mistakes": "forcing the hips down if they don't reach (place a cushion under them); pain in the knees, in which case place a rolled towel behind them or skip it"
 },
 "bird_dog": {
  "cue": "On hands and knees, reach one arm forward and the opposite leg back, hold still, return slowly. Back stays flat like a table. (Per side.)",
  "steps": [
   "Start on hands and knees, hands under shoulders, knees under hips. Brace your abs gently and keep your neck long.",
   "Slide one leg straight back and reach the opposite arm forward at the same time, until both are level with your back.",
   "Hold for 3 s without rotating the hips or arching the lower back. Imagine a glass of water on your back.",
   "Return slowly, then switch sides. If it's easy, pause 5 s or draw the elbow and knee together under you between reps."
  ],
  "mistakes": "arching the lower back; hips rotating open; lifting the leg higher than the back; rushing. Stop at any sharp pain"
 },
 "arm_swings": {
  "cue": "Stand loose. Swing one arm up in front as the other goes back, like pendulums. The hips turn and drive the arms.",
  "steps": [
   "Feet hip-width, knees soft, arms heavy.",
   "Turn your hips a little from side to side.",
   "Let the arms follow: one swings forward and up toward the forehead, the other back past the hip. Then change.",
   "Start small. Let the swing grow by itself."
  ],
  "mistakes": "lifting the arms with the shoulders; shrugging; leaning back at the top"
 },
 "body_wave": {
  "cue": "Sink through ankles, knees and hips with the arms down, then rise and let the arms float up overhead.",
  "steps": [
   "Feet hip-width. Bend ankles, knees and hips a little, back flat, arms hanging in front of the knees.",
   "Push the floor away and stand up. The arms swing up in front and overhead.",
   "Finish tall, squeezing the glutes lightly. Coming up on the toes is fine.",
   "Let the arms fall and sink into the next one. About 3 s each."
  ],
  "mistakes": "pushing the hips forward and bending the low back at the top; rounding the back at the bottom; rushing"
 },
 "dead_arms": {
  "cue": "Turn from the hips, side to side. The arms hang like ropes and wrap around you.",
  "steps": [
   "Feet a bit wider than your hips, knees soft, arms completely loose.",
   "Turn hips and chest to the right and let the back heel lift. The arms swing around: one hand lands softly on the front of the shoulder, the other behind the hip.",
   "Turn back through the middle to the left.",
   "Find an easy rhythm."
  ],
  "mistakes": "feet glued to the floor, so the knees or the low back take the twist; throwing the arms; hitting hard"
 },
 "trunk_twist": {
  "cue": "Knees soft, slight lean forward, forearms up in front of the chest. Turn the chest slowly from side to side.",
  "steps": [
   "Feet wider than shoulders, knees bent a little, back flat, leaning slightly forward from the hips.",
   "Hold the forearms level in front of the chest, shoulders down.",
   "Turn the chest to one side until it stops by itself, then to the other. About 2 s each way.",
   "Hips may follow a little."
  ],
  "mistakes": "jerking the elbows back; twisting only in the low back; turning the knees inwards"
 },
 "marches": {
  "cue": "Open the arms wide, then bring one knee up and both hands down to the thigh. Change legs.",
  "steps": [
   "Stand tall, arms open to the sides, chest open.",
   "Lift one knee to about hip height and bring the hands down to pat the thigh.",
   "Put the foot down, open the arms again, and change legs.",
   "Slow enough to be steady: this is also balance practice."
  ],
  "mistakes": "bending the back down to meet the knee; leaning back; stamping"
 },
 "light_bounces": {
  "cue": "Loose body, soft knees. Bounce by lifting only the heels. Shoulders and hands heavy.",
  "steps": [
   "Feet hip-width, arms hanging.",
   "Lift the heels a little and let them drop softly, about two per second.",
   "Keep the toes on the floor the whole time.",
   "Shake out the hands and shoulders while you bounce. Shifting left and right is fine."
  ],
  "mistakes": "jumping; hard heels; stiff knees; clenched jaw or shoulders"
 },
 "golf_swings": {
  "cue": "Swing both arms loosely from one side to the other, up over the shoulder. Hips, chest and head turn together.",
  "steps": [
   "Feet wider than your hips, knees soft.",
   "Swing the arms down and across, then up to one side. Turn hips, chest and head with them, and let the back heel lift.",
   "Swing down through the middle and up to the other side.",
   "Half speed the first 20 s."
  ],
  "mistakes": "keeping the back foot flat, so the knee twists; leaning back at the end; whipping the arms"
 },
 "ballet_squat": {
  "cue": "Wide stance, toes out. Sink straight down with the arms crossing low, rise with the arms crossing overhead.",
  "steps": [
   "Feet wider than shoulders, toes turned out about 30-40 degrees.",
   "Sink straight down, chest up, knees over the toes. Let the hands cross low in front of you.",
   "Stop with the thighs well above level.",
   "Stand up and let the arms cross overhead. About 3 s each."
  ],
  "mistakes": "bending forward; knees falling inwards; going deep and fast"
 },
 "horse_stance": {
  "cue": "Wide stance, toes forward, sink and hold. Back upright, knees over the toes. Breathe.",
  "steps": [
   "Start with the feet together and walk them out, about twice shoulder-width.",
   "Toes forward or slightly out, whichever feels better in the knees.",
   "Sink until the thighs start working, back upright, tail slightly tucked.",
   "Hold 30 s with calm breathing, hands together in front of the chest."
  ],
  "mistakes": "knees falling inwards; leaning forward; holding the breath; going so low that the back rounds"
 },
 "body_tapping": {
  "cue": "Loose fists or flat hands. Tap lightly along your arms, chest, hips and legs. Relax what you tap.",
  "steps": [
   "Tap from one hand up the arm to the shoulder and chest. Change arms. About 15 s each.",
   "Tap hips and buttocks, then down the outside of the legs and up the inside. About 30 s.",
   "Bend the knees when you reach down."
  ],
  "mistakes": "tapping hard; tapping the spine, the kidneys or the back of the knees; tense shoulders"
 },
 "slow_breathing": {
  "cue": "Stand or sit. In through the nose for 4 s, out for 6 s. Shoulders down.",
  "steps": [
   "One hand on the belly, one on the chest.",
   "Breathe in for 4 s and feel the lower hand move.",
   "Breathe out for 6 s. About six breaths in a minute.",
   "Shorter is fine if it feels strained."
  ],
  "mistakes": "lifting the shoulders; taking too big breaths"
 },
 "thread_needle": {
  "cue": "On hands and knees, slide one arm under your chest until the shoulder rests on the floor. Hips stay over the knees. Breathe. (Per side.)",
  "steps": [
   "Hands under shoulders, knees under hips, on a mat.",
   "Lift your right hand and slide it to the left, under your chest and behind your left hand, palm up.",
   "Let the right shoulder and the side of your head come down to the floor. The left hand stays on the floor and helps carry the weight.",
   "Breathe out and turn your chest a little more to the left. You should feel it between the shoulder blades. Hold 30 s.",
   "Push the left hand into the floor to come back up, then switch sides."
  ],
  "mistakes": "resting your weight on the neck; hips sliding sideways or back to the heels; forcing the twist; holding the breath",
  "extra": [
   [
    "Livelier version",
    "between holds, reach the same arm up to the ceiling and follow it with your eyes, then thread it under again. 6-8 slow reps."
   ]
  ]
 },
 "adductor_rock_back": {
  "cue": "On one knee and both hands, other leg straight out to the side. Rock your hips back until the inner thigh pulls, then forward again. (Per side.)",
  "steps": [
   "Start on hands and knees, with a pad under the knee.",
   "Stretch your right leg straight out to the side, in line with your left knee, whole foot on the floor, toes forward.",
   "Keep your back flat and push your hips back toward your left heel until you feel the right inner thigh.",
   "Pause for 2 s, then rock forward. Finish all reps, then switch sides."
  ],
  "mistakes": "rounding the low back to get further; the straight leg drifting backwards; bouncing at the end"
 },
 "hip_switch_90_90": {
  "cue": "Sit with both knees bent 90 degrees, both pointing the same way. Swing the knees over to the other side, heels staying in place. (One switch each way = one rep per side.)",
  "steps": [
   "Sit on the floor, feet wider than your hips, hands on the floor behind you.",
   "Let both knees fall to the right: the front leg and the back leg each make a 90 degree angle.",
   "Sit tall for 2 s. You should feel it in the front leg's buttock and inside the back hip.",
   "Lift both knees and let them fall to the left, turning on your heels. Go slowly."
  ],
  "mistakes": "collapsing backwards; forcing the knees to the floor; moving fast. A twist in the knee means lean back more on your hands"
 },
 "worlds_greatest_stretch": {
  "cue": "Long lunge, hand on the floor inside the front foot, other arm turned up to the ceiling. Slow, follow the hand with your eyes. (Per side.)",
  "steps": [
   "Step your right foot into a long lunge, back leg nearly straight, on the ball of the back foot.",
   "Put your left hand on the floor, inside and level with the right foot.",
   "Drop your right elbow toward the floor beside the foot, breathe out.",
   "Turn your chest to the right and reach the right arm to the ceiling. Hold 2-3 s.",
   "Bring the hand down. Finish all reps, then switch sides."
  ],
  "mistakes": "front heel lifting; front knee falling inwards; turning only the arm, not the chest; back knee sagging. Too hard: rest the back knee on the floor",
  "extra": [
   [
    "Wrist",
    "if the wrist complains, put the weight on a fist or a dumbbell handle."
   ]
  ]
 },
 "downward_dog": {
  "cue": "Hands and feet on the floor, hips high, body like an upside-down V. Push the floor away, long back, heels reaching down.",
  "steps": [
   "Start on hands and knees, hands shoulder-width, fingers spread.",
   "Tuck your toes and lift your hips up and back.",
   "Bend the knees a little and make the back long first. Then straighten the legs as far as the back stays flat.",
   "Let the heels sink toward the floor. They don't have to reach it. Head between the arms. Hold 30 s."
  ],
  "mistakes": "rounding the back to get the legs straight; shoulders up at the ears; weight hanging in the wrists. Short hamstrings: keep the knees bent, that is right for now",
  "extra": [
   [
    "Wrist",
    "if the wrists complain, put the hands on a bench or a wall instead."
   ]
  ]
 },
 "doorway_chest_stretch": {
  "cue": "Forearms on the door frame, elbows at shoulder height. Step through until the chest pulls. Ribs down.",
  "steps": [
   "Stand in a doorway, forearms against the frame on each side, elbows bent 90 degrees and level with your shoulders or slightly lower.",
   "Step one foot forward through the door.",
   "Lean your whole body forward until you feel the stretch across the chest. Hold 30 s, breathing out slowly."
  ],
  "mistakes": "arching the low back instead of leaning; elbows above the shoulders; pushing into a pinch at the front of the shoulder"
 },
 "chest_supported_row": {
  "cue": "Chest on an incline bench, arms hanging. Pull the elbows back toward your hips, squeeze the shoulder blades, lower slowly.",
  "steps": [
   "Set a bench to about 30-45 degrees. Lie with your chest on the pad, chin just over the top edge, feet on the floor.",
   "Hold a dumbbell in each hand, arms straight down, palms facing each other.",
   "Pull the elbows back toward your hips, forearms hanging straight down. Pause 1 s.",
   "Lower over 2 s to straight arms."
  ],
  "mistakes": "lifting the chest off the pad; shrugging; swinging the dumbbells back toward the hips with the forearms"
 },
 "suitcase_carry": {
  "cue": "One dumbbell at your side, like a suitcase. Walk tall and level, as if you carried nothing. (Per side.)",
  "steps": [
   "Pick up one dumbbell with a flat back, arm straight at your side.",
   "Stand tall: shoulders level, ribs down.",
   "Walk with slow, short steps for 30 s, turning when needed. The side without the weight does most of the work.",
   "Put it down with control, then switch hands."
  ],
  "mistakes": "leaning away from the weight or toward it; shrugging; rushing. If you can't stay upright, it's too heavy",
  "extra": [
   [
    "Grip",
    "stop if the fingers or wrist complain."
   ]
  ]
 },
 "cossack_squat": {
  "cue": "Wide stance. Sit down over one leg, the other leg straight. Heel down, chest up. Then the other side.",
  "steps": [
   "Stand about twice shoulder-width, toes slightly out. Hold a rack or post at first.",
   "Shift your weight over the right leg and sit back and down. The left leg stays straight and its toes may turn up.",
   "Go only as deep as the right heel stays down and the knee follows the toes.",
   "Push through the whole right foot back to the middle, then go left."
  ],
  "mistakes": "heel lifting; knee falling inwards; rounding the back to get deeper; dropping into the bottom"
 },
 "lateral_step_down": {
  "cue": "Stand on one leg on a low step. Lower the other heel to the floor beside it over 3 s, touch lightly, stand up again. (Per leg.)",
  "steps": [
   "Stand sideways on a 10-15 cm step, one leg on the step, the other hanging free beside it.",
   "Push your hips back a little and bend the standing knee slowly.",
   "Tap the floor with the free heel, without putting weight on it.",
   "Stand up by pushing through the whole standing foot. Finish all reps, then switch."
  ],
  "mistakes": "knee falling inwards; hip dropping on the free side; dropping the last bit; pushing off the floor foot"
 },
 "cable_woodchop": {
  "cue": "Handle high at one side. Pull it down across your body to the opposite hip, arms long. Turn hips and chest together. (Per side.)",
  "steps": [
   "Set the pulley above head height. Stand side-on, an arm's length away, feet wider than your shoulders.",
   "Hold the handle with both hands, arms almost straight, up toward the pulley.",
   "Turn your chest and hips and pull the handle down across your body to the far hip. The back foot may turn on its toes.",
   "Return over 2 s. Finish all reps, then switch sides."
  ],
  "mistakes": "pulling with the arms; twisting only the low back while the hips stand still; going too heavy"
 },
 "sl_calf_raise": {
  "cue": "Ball of one foot on a step, heel hanging. Rise as high as you can, pause, lower slowly below the step. (Per leg.)",
  "steps": [
   "Stand on a step with the ball of one foot, the other foot off the floor. Hold on to something for balance.",
   "Rise straight up over the big toe and second toe. Pause 1 s.",
   "Lower over 3 s until the heel is below the step.",
   "Finish all reps, then switch. When 15 are easy, hold a dumbbell."
  ],
  "mistakes": "short range; ankle rolling outwards; bouncing; bending the knee to help"
 },
 "scap_pull_up": {
  "cue": "Hang with straight arms. Pull only the shoulder blades down, so your body rises a few centimetres. Arms stay straight.",
  "steps": [
   "Hang from the bar, hands just outside shoulder width, arms straight, shoulders up by the ears.",
   "Without bending the elbows, pull the shoulder blades down and slightly together. Your head rises 3-5 cm between the arms.",
   "Hold for 2 s and feel the muscles under the armpits.",
   "Let the shoulders rise again, slowly."
  ],
  "mistakes": "bending the elbows; swinging; making it bigger than it is"
 }
};
