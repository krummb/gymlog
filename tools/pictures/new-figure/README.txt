New figure (all 58 drawn, not released). Real body mesh, posed and drawn in the same picture style.
Needs: MakeHuman base mesh, targets, rig and weights (CC0) from github.com/makehumancommunity/mpfb2,
path set in mesh.py (D). Compile: gcc -O3 -march=native ras.c -o ras -lm. Also needs the older scripts one folder up.
muscles.py all muscle groups and grooves | mesh.py body shape | skin.py face removal, muscles, posing | look.py quick views | studio.py draws a picture | t1.py test poses
All 58 pictures: ten.py (first ten), na.py, nb2.py, nc.py, nd.py (nb.py = shared helpers). Run e.g. python3 nd.py childs_pose -> out/N_childs_pose.png (1040 px, transparent). overview.py = labelled sheets.
review/all = every picture on the app's dark background, for the skating chat. Not released.

ne.py = the 30 pictures of the paused gym program (review/gym-program), overview2.py = their sheets. Not released.

extra.py = more angles of the same poses (test of six exercises, 30 Dec). angles.py = finds the camera that shows most of the main muscle and fits the frame.

loops.py = moving pictures (animated WebP), review/loops = the first ones with all frames as a sheet. Not released.
