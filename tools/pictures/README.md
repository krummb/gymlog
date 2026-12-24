# Exercise pictures (style G, "X-ray glow")

Not used by the app. These scripts draw `img/<id>-1.webp`.

Needs: Python 3 with numpy, Pillow and shapely; gcc with OpenMP; `rsvg-convert`; DejaVu fonts.

    mkdir -p out
    gcc -O3 -march=native -ffast-math -fopenmp rm.c -o rm -lm
    python3 sheet.py                 # all, or: python3 sheet.py side_plank

Result: `out/C1_<id>.png` (1040 px, transparent) and `sheet.png` (overview). Save as 500 px WebP, quality 88.

- `rm.c`: ray marcher. `body.py`: the body, hands and poses helpers. `pilot.py`: the exercises (poses, camera, arrows). `colours.py`: the final look (transparent background).
- `fig.py`, `clay.py`, `styles.py`: arrows, shared helpers and the earlier style drafts.

Rules: end position solid, start position as an outline, arrow between. Holds and cardio show one position. Orange = main muscles, yellow = helpers.

Pose rules come from the skating chat: project doc `picture-review.md`.
