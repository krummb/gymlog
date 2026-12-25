# Exercise pictures (style G, "X-ray glow")

Not used by the app. These scripts draw `img/<id>-1.webp`.

Needs: Python 3 with numpy, Pillow and shapely; gcc with OpenMP; `rsvg-convert`; DejaVu fonts.

    mkdir -p out
    gcc -O3 -march=native -ffast-math -fopenmp rm.c -o rm -lm
    python3 overview.py              # the pilot 5
    python3 batch2.py                # batch 2; one: python3 batch2.py low_walk; quick preview: add -p
    python3 batch3.py                # batch 3
    python3 batch4.py                # batch 4
    python3 batch5.py                # batch 5; also draws any earlier id by name

Result: `out/C1_<id>.png` (1040 px, transparent) and `sheet.png` / `sheet2.png` (overview). Save as 500 px WebP, quality 88.

- `rm.c`: ray marcher. `body.py`: the body, hands and poses helpers. `pilot.py`: the exercises (poses, camera, arrows). `colours.py`: the final look (transparent background).
- `fig.py`, `clay.py`, `styles.py`: arrows, shared helpers and the earlier style drafts.

Rules: end position solid, start position as an outline, arrow between. Holds and cardio show one position. Orange = main muscles, yellow = helpers.

Pose rules come from the skating chat: project doc `picture-review.md`.

`all.py` draws everything (`python3 all.py`, one: `python3 all.py side_plank`, quick preview: add `-p`). Allow about 45 minutes for all 51.

`body.py` is the natural slim figure (user's choice, 2026-12-25). `body_cartoon.py` is the first figure, kept for reference.
