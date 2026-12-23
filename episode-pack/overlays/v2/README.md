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

## Lessons from the second full overlay file (23 Dec 2026, 24 fps edit, 2:28:38)
- **Frame rate:** match the owner's edit (this one was 24 fps). `OUT_FPS=24 python3 render.py <first frame> <end frame> out.mov qtrle`;
  overlay frames are still captured at 30 fps and picked by time. Render in 4 parts, join with ffmpeg concat (`-c copy`).
- **Layout:** use `layout_turban.py` (host's red turban), not nearest-reference matching. Measure at 4 fps around every
  name bar, chapter marker and L-bar, splitting sampling windows at the edit points, and keep 1 s of margin both sides.
- **Subscribe:** the owner's animation has its bar in the middle of its own frame. Crop it to the alpha box
  (x 400–1584, y 467–828), scale 80 % and place its top at y 820, centred; otherwise it covers mouths.
- **Chapter markers:** top left touches the host's turban on split shots. Compact left version (number 64 px, title
  ≤ 360 px wide, ≤ 24 px) on full-screen shots; the same block at x 1000 (top of the guest's half, left of the logo)
  on split shots. Pick the version from the measured layout.
- **Sound effects:** the files named in `comp.SFX` were not in the Drive Overlay Kit. vidIQ's free sound library
  (`vidiq_sound_effect_search`, `includeAudioUrls`) gave stand-ins; they sit on their own track, so the owner can swap them.
- `mix.env` now uses a running sum; the old convolution took tens of minutes on 10 min of audio.
- A full 4K proxy of a 2.5 h episode takes over an hour here. Pull keyframes (`-skip_frame nokey`) and single frames
  from the raw file instead; ffmpeg background jobs need an explicit long timeout.
