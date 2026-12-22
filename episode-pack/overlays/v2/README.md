# Episode overlay file, version 2 (13 Dec 2026)

Tools that built the first full overlay file (83 overlays, 1:27:51, transparent, sound effects on their own track).
Rules they follow: `../../trailer/STANDARD.md`, section 6b. No episode material lives here: names and chapters come
from `names.json`, timings from your work folder. Everything reads and writes the folder in `WORK` (default `work/`).

## Steps
1. Put the final episode in `$WORK/ep.mp4`, its .srt and the YouTube kit (chapter list) next to it.
2. `scan.py`: layout of every frame at 2 fps (split / full-screen guest / full-screen host); set the reference
   times in `../../trailer/layout.py` for the new episode first. Then turn labels into runs (see `timetable.py`).
3. `timetable.py`: builds the timetable from the STANDARD rules. The name-bar, Subscribe, Patreon and newsletter
   times in it are EXAMPLES from the first episode: set them per episode, then post the timetable for the owner's OK.
4. In `$WORK/ov/`: write `names.json` ({gf, gl, grole, tot, chapters}), run `build.py` (one HTML page per overlay),
   capture with `capcss.js` (CSS pages) and `caplogo.js` (needs `logo.html` + `logo.png`). Subscribe frames come from
   the owner's `YT_Sub_Animation.mov` (Drive "Overlay Kit"), scaled to 80 % at the bottom centre, 30 fps, numbered from 0000.
5. `reel.py`: a short preview of every overlay with its sounds over real moments. Send it before the full render.
6. `render.py A B out.mov qtrle`: renders a time range; run 4 ranges in parallel, join with ffmpeg concat, add the
   sound-effects track (built with `comp.cues` + `mix.place`, AAC) as its own audio track.
7. Checks: `facecheck.py` (needs the YuNet face model, path in `YUNET`), QR scan on rendered frames (OpenCV), and a
   contact sheet of start / middle / end of each overlay type.

## Delivery
GitHub releases are blocked from cloud sessions. Use a private repo with Git LFS (file under 2 GB), give the owner the
"Download raw file" link, and delete the repo once he has it (LFS storage is only freed when the repo is deleted;
deleting a repo also has to be done by the owner in GitHub settings).
