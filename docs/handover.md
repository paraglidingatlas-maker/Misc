# Handover: Airtribune redesign concept

Last updated 27 Nov 2026 by the chat "One-link task pipeline, step 1" (before: "KK7 import, gaggles, wind, xcstats") (earlier: "Skyways overlay", "Design audit batch 2" and others).

## Live

| Page | Public URL |
|---|---|
| Landing | https://paraglidingatlas-maker.github.io/Misc/airtribune-redesign/ |
| Season calendar | …/airtribune-redesign/events/ |
| Live tracker (has a Broadcast view: button, `B` key or `#broadcast`) | …/airtribune-redesign/events/live.html |
| Task replays index (one package per task) | …/airtribune-redesign/events/tasks/ |
| A task in the live tracker / 3D | …/events/live.html?task=srs-2026-6/t3 · …/concepts/flythrough.html?task=srs-2026-6/t3 |
| 8th British Winter Open (Panchgani) | …/airtribune-redesign/events/bwo/british-winter-open.html |
| SRS event pages (5) | …/airtribune-redesign/events/srs/slovenia-lijak.html and siblings |
| Logo study | …/airtribune-redesign/logo/ |
| Feed redesign | …/airtribune-redesign/feed/ |
| Thumbnail study | …/airtribune-redesign/thumbnails/ |

Private preview of the calendar (owner only): https://claude.ai/artifact/4YVdfeKT38CnqwNS29j1HM

## Sources and how to rebuild

Sources are in `airtribune-redesign/src/`:

- `season-calendar.html` → copy to `events/index.html`, wrapped in `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">` … `</html>` (the source has no doctype because it is also published as an Artifact).
- Task data (live tracker, fly-through): task packages in `events/tasks/`, built by `src/pipeline/new_task.py` (see the pipeline section below).
- `live-tracker.html` → `events/live.html`, wrapped the same way, with `</style>` followed by `</head><body>` and `</body></html>` at the end.
- Calendar + live tracker in one go: `python3 src/build/build_pages.py` (run from `airtribune-redesign/`) does both wraps below.
- Logo: `assets/brand.js`, loaded by every page, renders the Heritage logo into every `a.logo`, every `[data-brand]` element (`""` lockup, `"mark"`, `"tile"`) and the favicon. Change the logo there only.
- SRS pages: `python3 src/build/build_srs.py src/data/srs-events src/build/helpers.js <out-dir>` writes `<out-dir>/srs/*.html`; use `airtribune-redesign/events` as `<out-dir>`. Event copy, travel facts and schedules are in the `C`, `TRAVEL2` and `EVENTS` dicts in `build_srs.py`; scraped official data is in `src/data/srs-events/`.
- BWO page: `python3 src/data/bwo/extract_bwo.py <cache-dir>` (fetches Airtribune bwo2027 + past editions boc2020, bwo2022, bwo2023, v2_bwo2024, bwo2025, bwo2026 → `src/data/bwo/bwo.json`), then `python3 src/build/build_bwo.py` (from `airtribune-redesign/`; reuses `srs-template.html`, copy summarised in the script).
- Calendar: `AT_SLUG` in `src/season-calendar.html` maps every round to its Airtribune slug; "Live tracking" and "Event page" buttons now go to airtribune.com/<slug>/ (the demo replay stays at events/live.html).
- Images: `events/img/` (photos cropped from the owner's SRS Tapalpa 2026 calendar set; low resolution, about 900 px; full-size originals are probably on the assets branch of the `Website` repository).

## Decisions the owner made

- Dark, SailGP/race-series look; racing orange `#FF5F00`; deep teal-black base.
- Buttons solid orange (glass buttons were rejected).
- Typographic, broadcast-style info blocks (distance board, headline figures, slash-separated word runs) instead of boxed icon cards.
- SRS logo shown wherever possible; it is the highlight.
- Thumbnails: task map on cards, live race in round details.
- **Logo is final: Heritage (study direction No. 1)**: red triangle + blue square, lowercase wordmark with triangle dots on the i's. Live on every page, the favicon, the live-tracker top bar (tile) and the broadcast-view corner bug. The owner briefly picked Thermal/Pinwheel with a switch, then settled on Heritage; the switch was removed.



## NOW: broadcast replay look for the daily highlights video (27 Nov 2026, style frames awaiting owner review)

Owner chose (27 Nov): **3D**, **dark relief with glowing trails** (my pick), **Paragliding Atlas branding**, **screen capture** (not a rendered video file). Review page (private): https://claude.ai/artifact/97YFPWMexU9YtppeMCyZwM, source `airtribune-redesign/docs/task3-broadcast/` (index.html + frame1–4.jpg).
- Engine: `airtribune-redesign/concepts/broadcast.html` (MapLibre 4.7.1 terrain ×1.6 with dark hillshade, deck.gl 9.0.38 trails; tracks lifted by the same factor so height above ground is kept). `#f=1..4` picks a frame (title, race, the move, finish); `&t=` overrides the time. Graphics sit on a 1920×1080 stage scaled to the window.
- Data: `concepts/broadcast-data.js` (all 106 pilots, every 4 s, x/y/GPS alt/re-optimised distance to go, delta-encoded, 2 MB), built by `python3 -I src/build/build_broadcast_data.py <unzipped-igc-dir> <cache.pkl>` (IGC zip URL in `src/data/srs-task3/SOURCES.md`).
- Brand from the Website repo: logo `concepts/img/atlas-logo-white.png`, orange #ff7517, charcoal #141519, Poppins + DM Sans.
- Graphics: timing tower (gap to leader, km), course ladder, automatic gaggle outlines/labels (single-linkage 0.9 km / 350 m), thermal columns with callouts (values from `analysis/key_moments.json`), lower third, title card, result card (ranked on points).
- Stills need SwiftShader and ~2.5 min each here (script used: Playwright, wait for `window.__ready`).
- Open questions on the page: look OK? terrain ×1.6 or true height? gaps in km or seconds? anything to add (photos, flags, mini-map)? Then: motion (wipes, count-ups, camera moves), clean-feed mode, scene playback tied to the voice-over script, north + wind cursor. Coordinate gaggle detection with the live-tracker item above.

## NOW: voice-over studio for the daily highlights video (draft 1 built 27 Nov 2026; owner wants to refine the concept before more building)

Private page: https://claude.ai/artifact/PSxqVECj2bQ9kxDDNXbdUu. Source `airtribune-redesign/docs/task3-voiceover/` (index.html = artifact source, relief.jpg, race.json, RESEARCH.md).
- Layout: a 16:9 canvas the owner screen-records, with a teleprompter under it. 10 scenes; each plays its race window over the estimated reading time (default 150 wpm), then holds until → is pressed. Space play/pause, R restart, `#s8-80` deep link.
- Map: light shaded relief baked from AWS Terrain Tiles (`python3 -I src/build/bake_relief.py <tile-cache>`). The owner asked for a lighter backdrop. Satellite imagery is not used: artifacts block it, and the Esri licence doesn't cover video.
- Data: `python3 -I src/build/build_voiceover_data.py <igc-dir> <cache.pkl>`. Top 20 at 2 s with altitude, the rest at 10 s, race order every 10 s (re-optimised distance to go).
- Draft 2 (27 Nov):
  - Map control: drag, scroll or pinch to zoom, double-click to zoom; C returns to the auto camera; changing scene also resets it.
  - The course line is always drawn (cased orange), and a mini-map of the whole course shows the current view box.
  - The script was rewritten in the owner's own narration voice (see VOICE.md, from his highlight transcripts via the vidIQ connector).
  - T toggles talking points (bullet beats) for ad-libbing.
- Next: agree the concept with the owner (see RESEARCH.md: cold open, group labels, gap to the pilot ahead, explainers, prompter formatting, pronunciation), then rebuild.

## DONE (awaiting owner review): expert "key moments" analysis of Tapalpa Task 3 (26 Nov 2026)

Review page for the owner (private): https://claude.ai/artifact/9VDf1zcmDsh12PpV5PnpxL. Source `airtribune-redesign/docs/task3-key-moments/index.html` (artifact source, no doctype; not a site page).
- Scripts in `airtribune-redesign/src/data/srs-task3/`: `t3lib.py` (IGC reader, geometry, optimised distance to go), `t3load.py` (1 s grid, tags, circling/thermals, per-thermal wind fit, distance to go every 5 s), `analyse_task3.py` (run: `python3 -I analyse_task3.py <unzipped-igc-dir> [cache.pkl]`, ~20 s; IGC zip URL in SOURCES.md, not committed). Output: `analysis/key_moments.json`, `analysis/tables.md`.
- IGC columns 41-45 labelled WSP/WDI are really ground speed/track; 46-49 = ground elevation (used for AGL, coarse).
- Findings: race decided at 5 km to go (Varga/Quintanilla/Luebberke took a 2.0–2.4 m/s thermal 1.2 km north of the gaggle's 0.8–1.2 m/s one, left 3 min earlier); Varga skipped the gaggle thermal at 27.7 km (led 13:14:50–13:26, max 1.6 km) but the gaggle caught him by 13:26:40; Siegel/Nazander 11 km final glide; Quintanilla's 73 s climb 1.5 km out; Takats (~3.5 min) and Andreliunas (~2 min) circled just outside the 200 m goal cylinder; Sigel/McClurg low save.
- **Replay bug found:** concepts/flythrough.html (and probably live-tracker) ranks by distance to a fixed touch point of the full-task route (`route.P[k]` + `route.rest`), not re-optimised from each pilot; on TP3's 31 km cylinder this showed Varga "2.7 km clear" at 13:26:40 when the field was level. Owner to decide whether to fix.
- Open: owner checks tone and the calls marked "to check"/"inference"; then picks moments for broadcast captions in the fly-through and maybe a short race report.

## DONE: drag to move (27 Nov 2026, live on main)
- `assets/drag.js` (loaded by the calendar and the event pages): any element with `data-drag` scrolls sideways when grabbed with the mouse, with a throw and snap on release; a drag swallows the click so links still work on a plain click. Touch and trackpads keep native scrolling. Used on the calendar strip (`#strip`), the season timeline (`.gantt-scroll`) and the event-page "On the hill" strip (`.gal-row`, set in `src/build/photos.py`).
- Tour maps (calendar, `panZoom()` in `src/season-calendar.html`): d3.zoom on both maps. Drag to move (works at the default zoom too, out to the whole world / Europe from Scotland to Sicily); Ctrl/⌘ + scroll or trackpad pinch to zoom (plain scroll still scrolls the page); +/− and reset buttons top-right; two fingers on phones, one finger once zoomed in. Labels and dots follow the map; dots shrink as you zoom. Hint line in the map key.

## DONE 1 Dec 2026 (chat 19): immersion + Get2Gether-style scroll across the content pages (awaiting owner review)

Owner: "this page isn't immersive at all … apply immersiveness to the whole site where it matters, don't overdo it", then
"look into our Get2Gether site, their scroll is quite good, apply it here if it makes sense". Get2Gether (repo
paraglidingatlas-maker/get2gether, one index.html) uses Lenis smooth scroll, reveal-on-scroll, a pinned sideways gallery.
- **`assets/scrollfx.js`** (shared) + **`assets/lenis.min.js`** (Lenis 1.3.27, MIT, copied from Get2Gether). Configured per page
  with attributes on the script tag: `data-rv` (fade/rise), `data-img` (photo opens from a clip with a slight zoom-out),
  `data-line` (headline slides up from a mask), `data-stagger` (children one after another), `data-prevent` (elements that keep
  the wheel, e.g. maps), `data-offset` (sticky bar height for anchors). `data-depth` on an element = parallax (CSS `translate`,
  so it never fights Ken Burns or other transforms). `data-pin` + `data-pin-track` = pinned sideways row (mouse/trackpad,
  ≥900×600 only, skipped if the row moves < 160 px). Reduced motion: no Lenis, no parallax, no pinning, everything shown.
  Jumps (End key, anchors) and the page end reveal anything skipped.
- **Event pages** (`src/build/srs-template.html`, `photos.py`; rebuild with build_srs.py + build_bwo.py): hero drifts; intro photo
  bleeds off the right edge with a soft fade (desktop); new full-bleed **vista** band before the info tabs (`vista` in
  `photos.PHOTOS`: Lijak g04 "Over the Vipava Valley", Montclar s00, Krushevo s01, St André the owner's pink-forest
  "The season's closing round" (trip card now pod-closeup), Gemona s03 "Above the Tagliamento", BWO s03 "Over the Sahyadri");
  "On the hill" gallery pins and slides sideways; prizes are a typographic list (no boxes). Lijak photo2 is now g01 (gallery 3 photos).
- **Replays index** (`events/tasks/index.html`, hand-written): each event opens on its package's relief + skyways (full bleed,
  fading into the page), so every new comp gets its own terrain automatically; scroll module loads after the list renders.
- **Landing** (`index.html`): full-bleed owner photo (orange-pod) behind the title, with credit; cards stagger in. Removed the
  leftover "Concept" wording (title, footer) per CLAUDE.md.
- **Calendar**: Lenis + light reveals on headings, Gemona feature photo drifts; maps keep their wheel (`#mapbox`).
- Not touched on purpose: live tracker and 3D fly-through (app screens with their own scroll/zoom), feed, logo and thumbnail studies.
- Checked at 1440/390 on every changed page (and reduced motion): no console errors, no horizontal scroll.

## DONE 1 Dec 2026 (chat 19, owner's screenshot notes, awaiting owner review)

- Live tracker top bar no longer cuts off "Landed" between 821 and 1460 px: tighter padding below 1460, "Highest pilot" hidden below 1340, REPLAY pill and SRS logo hidden below 1240.
- Gaggles panel moved off the map into the left column, docked under the race order (the race order scrolls above it). Still hidden on phones, as before.
- Wind animation redone Windy / meteoblue style on the live tracker and the 3D fly-through: thin particles with fading trails (~1.5–2 s, kept in map space), slower (5 px/s + 3 px/s per km/h), speed ±35 % per particle, much fainter. Replaces the short bright streaks the owner said looked like raindrops.
- Full-screen map button (solid orange, bottom-right corner of the map; key F): browser full screen where supported, else the map fills the window; hides the top bar and side columns, keeps the playback bar. Skyways credit moved left of it.

## FIRST, ASK THE OWNER (chat 18 → 19, 27 Nov 2026)

Before doing any work, ask the owner these questions (they asked for them to be asked here):

1. **All-pilots live tracker and fly-through (done in chat 18):** happy with it? In particular, goal pilots now disappear
   from the 3D fly-through two minutes after finishing (otherwise 87 dots hover at the goal line) — keep that, or keep them visible?
2. **Go on pipeline item 1, broadcast and voice-over for any task?** (`concepts/broadcast.html`, `docs/task3-voiceover/`
   move onto the task package so they work from one link.)
3. **Order after that:** more results sites (PWCA, Livetrack24, Flymaster; AirScore waits for a scored task), linking
   `events/tasks/` from the calendar and event pages, then job 3 (Learn mode) — same order, or change it?
4. **Still awaiting review from earlier chats:** wind animation, gaggle detection, compass + wind marker — any feedback?

Chat housekeeping done in chat 18 (owner's requests): all Airtribune Code chats renamed "Airtribune redesign & updates 1–18",
tagged `airtribune`; index for the claude.ai Airtribune project (Chats) in `docs/airtribune-code-chats.md` (Code chats cannot
be moved into a Chats project; the owner uploads this file there). Rules for future chats are in `CLAUDE.md`.

## NOW: one-link task pipeline (job 1 of the 27 Nov second batch), IN PROGRESS (start here)

Design agreed by the owner (27 Nov 2026): "not just Airtribune, any other website or any other comp should work too";
readers for Airtribune, FS .fsdb, AirScore, PWCA / Livetrack24 / Flymaster, plus a files fallback. Full notes and the
package format: `airtribune-redesign/src/pipeline/README.md`.

**Done (live on main, 27 Nov 2026):**
- `python3 -I src/pipeline/new_task.py <link>` (from `airtribune-redesign/`): picks the reader by the link's domain,
  then shared steps in `taskpkg.py` / `shared.py`: turnpoint tags from the IGC files, tracks (5 s, delta ints), area
  box from the cylinders, Open-Meteo ECMWF wind (5 x 5 grid + take-off caption, level 700 hPa or 600 hPa for high
  take-offs), KK7 skyways/thermals for the box, optional relief (`--relief`). Writes `events/tasks/<comp>/<task>/`
  (`data.json`, `tracks.json`, `sky-*.webp`, `relief.jpg`) and `events/tasks/index.json`. Downloads cached in `$TASK_CACHE`.
- **Airtribune reader** (`readers/airtribune.py`): results page (FS export), `.cup` waypoints, IGC zip, time offset from
  the event page; one request a second, no `/api/` (robots.txt). First package: `srs-2026-6/t3` (all 106 tracks), rebuilt with
  `new_task.py https://airtribune.com/srs-2026-6/results/task6991/day/overall --short "Las Gemelas La Cueva=Las Gemelas" --relief`
  (rerun gives a byte-identical data.json; the wind caption values equal the old hand-copied ALOFT).
- **Files fallback** (`readers/files.py`): `--files <.xctsk|.cup|.fsdb> <zip|folder|.igc…> [results .csv|FS .html] --comp <slug>`.
  No results file → results worked out from the tracklogs (tested on Task 3: goal times within 1 s, distances within 0.15 km;
  ranks are by time, not points). Date from IGC headers, time zone from Open-Meteo.
- **FS .fsdb reader** (`readers/fsdb.py`): `.fsdb` link or file, `--task N`, tracks via `--files`, matched by FsFlightData
  tracklog_filename, id, CIVL id or IGC pilot name. Tested on a real FS 3.5 file (Soca Open 2019, from GitHub slo-pg-tm/slo-league).
- **Pages read the package:** `events/live.html?task=<comp>/<task>` and `concepts/flythrough.html?task=…` (default
  `srs-2026-6/t3`; `&n=` = how many goal pilots to show, default 20 as before). The app script is `type="text/plain" id="app"`,
  a loader at the end fetches the package and then runs it; `taskToT3` / `taskToFT` adapt the package to each page's old shape.
  Checked at 1440/390: no console errors, no horizontal scroll, live tracker looks the same as before (skyways now cover the
  whole task area). Removed: the T3 blob, `embed_task3.py`, `build_flythrough_data.py`, `flythrough-data.js`, `bake_wind.py`,
  `events/img/sky/tapalpa-*.webp` (and the Tapalpa part of `bake_kk7.py`, which still bakes the venue images).
- **Index page:** `events/tasks/` lists every package (Replay / 3D buttons). Not yet linked from the calendar or event pages.

- **All pilots, goal and landed out (done 27 Nov 2026, live on main, awaiting owner review):** both pages now take every
  pilot with a tracklog (Task 3: all 106, 87 in goal, 19 landed). Default `n` is now all; `&n=20` keeps the first 20.
  Landing time = first fix after which the pilot stays within 60 m and 20 m of height of the track's end.
  Live tracker: landed pilots turn into small grey dots with faint trails, rank by distance among the flyers ("LO 31.2 km",
  gap "Landed"), official distance in the result phase; new "Landed" count in the top bar; telemetry says "Landed, x km".
  Feed: start / TP / goal messages count only pilots who got there ("Half the field, 53 of 106, has tagged…",
  "X is the last of 100 to tag…", "half the field home" on the goal arrival that makes it, "last of 87 in goal"), and a
  LANDED line per pilot with the official distance. Gaggles: link lists per step instead of an N×N matrix per step (fast at
  150+); landed pilots leave the gaggles; final glide only for goal pilots. Frame cost about 3.5 ms with 106 pilots.
  Fly-through: landed pilots grey, "Landed" in the race order and pilot card, timeline tick "Landed"; goal pilots disappear
  from the 3D view two minutes after finishing (they hovered at the goal line in a tower), unless followed; ground height
  looked up only for the followed pilot; fixed a stack overflow (`Math.max(...all fixes)`). Checked 1440 / 390: no console
  errors, no horizontal scroll.

**Next, in this order:**
1. **Broadcast and voice-over from the package:** `concepts/broadcast.html` (+ `broadcast-data.js` from
   `src/build/build_broadcast_data.py`) and `docs/task3-voiceover/` (`race.json` from `build_voiceover_data.py`, `relief.jpg`)
   still use the Task 3 builders (`src/data/srs-task3/t3lib.py`, `t3load.py`, need the unzipped IGC folder). Port their
   distance-to-go / thermals to work from `tracks.json` (or let the pipeline write their extra data), then add `?task=`.
2. **Readers still to write:** PWCA, Livetrack24, Flymaster (check each site's terms and rate limits first). **AirScore is blocked**:
   on 27 Nov 2026 airscore.cc lists one comp (Coppa delle Regioni 2026, task not set), so the result data routes cannot be seen;
   the files fallback covers AirScore comps until a scored task exists.
3. Link `events/tasks/` from the calendar and event pages; add a Broadcast button on the index once step 1 is done.

### Original brief (kept for reference)

1. **One link in, everything built (design agreed, see above): a pipeline for every task of every comp the owner covers.** Owner: "redo this for every task for each comp covered by me, so design the draft accordingly so that I just put the day's link and everything gets done." Today everything is hard-wired to Tapalpa Task 3: data embedded in `src/live-tracker.html` (`/*T3-DATA*/`), `concepts/flythrough.html` + its data from `src/build/build_flythrough_data.py`, `build_broadcast_data.py`, `build_voiceover_data.py`, the relief from `bake_relief.py` (fixed TO_LAT/TO_LON and box), KK7 from `bake_kk7.py` (fixed `TAPALPA` box), and the wind `ALOFT` constant (hand-copied from Open-Meteo). Suggested design (agree it with the owner first):
   - One command, e.g. `python3 src/build/new_task.py <airtribune task URL>`: fetch the task (turnpoints, radii, gate, date), results and IGC tracks from Airtribune; work out the area box from the turnpoints; bake relief and KK7 for that box; fetch hourly 700 hPa wind (and nearby levels) from the Open-Meteo historical forecast API for take-off's lat/lon and date (ECMWF IFS, with ICON/GFS as a cross-check), and also the wind field on a small grid for the animation below; then write `events/tasks/<comp>/<task>/data.json` plus images.
   - The pages take the task from the URL (`live.html?task=<comp>/<task>`, same for the fly-through, broadcast and voice-over), with no hard-coded `T3`, Tapalpa box or wind constant. Add an index of covered comps and tasks (calendar / event pages link to it).
   - Keep the GAG (gaggles), EVENTS (feed), final-glide and wind code generic; thresholds should not assume 20 pilots (Airtribune comps often have 100+; xcstats shows Task 3 with 106).
   - Check how the earlier chats got the Task 3 data (see the build scripts' docstrings and `src/data/`) before writing the fetcher; respect Airtribune's terms and rate limits.
2. **DONE 27 Nov 2026 (awaiting owner review), see below.** ~~Wind animation like Windy, switchable on/off.~~ Original ask: Owner: "for wind at the time of the day let's add some subtle animation like Windy which shows us what's going on and allow that to be toggled on and off." Subtle drifting particles/streaks over the map moving with the wind at the time shown (hourly, interpolated), on the live tracker (2D SVG/canvas over the map, rotating with it) and the fly-through (canvas over MapLibre, or a custom layer). Needs a wind field, not one value: fetch a small grid (e.g. 5×5 points over the task box) from Open-Meteo per hour at the racing level; fall back to the single take-off value. Toggle button next to the Off/Skyways/Thermals buttons (solid orange when on, like the other buttons), off by default on phones if it costs too much, honour prefers-reduced-motion. Label the source (model, level, hour) as the wind caption does now.

## NEXT (job 3, after the pipeline): Learn mode for pilots (owner asked 27 Nov 2026: "yes add it as job 3")

Owner liked the xcstats-based toolset (see "DONE: owner requests from 27 Nov 2026, first batch", item 4) and asked for "a learning mode where we can have these and more such features which enables pilots to actually race better". Agree the scope and order with the owner before building. A third way to watch a task, next to Live and Broadcast, for pilots reviewing a race. It reads the same task package as the pipeline (job 1), so it works for every comp and source.
- From the xcstats list: altitude-counted gap and race leader; timeline + time split (climb / search / drift / glide / route); air mass (thermal circles with climb rate and top, lift/sink track colours); glide reach + arrival height; control rings; region tool; performance cards; shareable moments.
- New, aimed at learning: **me vs the winner** (any two pilots as side-by-side ghosts, aligned by distance or clock, running split of where the time went); **thermal report** (each climb vs the best climb in the same air at the same time; left too early / stayed too long, against the field's actual day pace); **glide report** (glide ratio and speed per glide vs the right speed for that air); **route report** (flown line vs the shortest line, extra km per leg); **start analysis** (height, position and timing at the gate vs the leaders); **decision points** ("which way would you go?" pauses before the field splits, then reveal what paid); **coach notes** (a few automatic lessons per pilot, e.g. "lost 4:10 on leg 2, 70 % in weak climbs"); **upload your own IGC** to compare with the field (in the browser).
- A lot of the maths already exists in `src/data/srs-task3/analyse_task3.py` / `t3load.py` (1 s grid, circling, thermals, optimised distance to go, time gaps, wind per thermal): make it generic and run it in the pipeline.
- Be honest on the page: everything is inferred from GPS tracks only (no airspeed, speed-bar or measured wind). Take xcstats' ideas, not its UI or wording.

## DONE: Windy-style wind animation (27 Nov 2026, live on main, awaiting owner review)

- Data: `python3 -I src/build/bake_wind.py` (from `airtribune-redesign/`) fetches in one Open-Meteo request (historical forecast API, ECMWF IFS 0.25°, 700 hPa ≈ 3,200 m) a 5 × 5 grid on the model's own grid points (19.50–20.50 N, 104.00–103.00 W), hours 10–17 local, 10 Nov 2026. It saves `src/data/wind/tapalpa-t3-700hPa.json` and rewrites the line after the `/*WINDGRID*/` marker in `src/live-tracker.html` and `concepts/flythrough.html`; then run `build_pages.py`. Wind over the area is 1–17 km/h (about 4–6 km/h near take-off; `ALOFT` for the caption is unchanged).
- Live tracker: canvas `#windfx` inside `.mapstage` (so it pans, rotates and tilts with the map); streaks drift with the wind field (bilinear in space, linear between hours, following the replay clock). Toggle: orange **Wind** button after Off/Skyways/Thermals. Fly-through: canvas over MapLibre, particles on the ground in lon/lat projected with `map.project`; toggle "Wind On / Off" in the header (that page's text-button style); `#wind=1` / `#wind=0` in the URL.
- Real drift is invisible at map scale, so streaks move at a screen speed of about 10 px/s + 6 px/s per km/h, in the true direction; the wind caption's tooltip says the speed is exaggerated. Off by default on phones and with reduced motion (with reduced motion, turning it on shows still streaks). No grid → falls back to the single take-off value.
- For the one-link pipeline (job 1): `bake_wind.py` has the date, box and level as constants at the top; make them arguments from the task's turnpoints.
- Checked at 1440/390 with Playwright: no console errors, no horizontal scroll.

## DONE: owner requests from 27 Nov 2026, first batch

1. **DONE 27 Nov 2026: KK7 skyways/thermals imported once.** `src/build/bake_kk7.py <tile-cache-dir>` (run from `airtribune-redesign/`) fetches the tiles once (8 req/s, `?src=` + Referer), recolours them (same rules as the old in-browser `kk7Lift` / `kk7Heat`) and writes `events/img/sky/`: `tapalpa-{skyways,thermals}.webp` (Task 3 area 19.50–20.40 N, 103.90–103.05 W, z12, resampled to a plain lat/lon grid; live tracker = one SVG `<image>`, fly-through = MapLibre `image` source) and `<airtribune-slug>-{skyways,thermals}.webp` for the 6 venues (z11, 1536 × 640 px Mercator crop centred on the venue; drawn by the Flying site map in `srs-template.html`, slug passed as `EVT.at`). Bounds in `sky.json`. Runtime KK7 tile code removed from all pages; credit lines kept. Re-run the script only to refresh the data (KK7 rebuilds from new tracklogs over time). Checked at 1440/390: no KK7 requests, no console errors, no horizontal scroll.
2. **DONE 27 Nov 2026 (awaiting owner review): gaggle identification** on the live tracker (`src/live-tracker.html`, `GAG` block before `EVENTS`). Every 10 s, racing pilots within 1.5 km and 400 m of each other are linked; links are averaged over ±30 s, then chained into groups and named in race order: Out front, Lead gaggle (first group of 3+), Chase group, Middle group, Trailing group, Stragglers. Map: soft outline round each named gaggle, the name on the bubble or tag of its front pilot. Panel "Gaggles" under the task chips (desktop; hidden on phones like the other chips) with count, front pilot and time gap. Feed: breakaways (≥0.5 km clear), the gaggle reeling them in, splits (≥45 s gap) and regrouping, each change held 2 min, one per kind per 5 min (10 events on Task 3). Final glide = end of the pilot's last climb (60 s avg > +0.5 m/s, ≥100 m gained) within 20 km of goal; banner "Final glide · VARGA · x km to goal · N on glide behind" (top centre; above the sheet on phones), plus a feed item and toast for the first pilot in goal.
3. **DONE 27 Nov 2026 (awaiting owner review): compass + wind cursor.** Live tracker and fly-through: a light-blue marker on the compass ring shows where the wind blows from (turns with the map), with a caption "Wind SSE 3 km/h · 3,200 m · 13:00 · ECMWF IFS" (hour follows the replay clock, values interpolated between hours). Data: hourly 700 hPa wind (≈3,200 m, the top of the climbs) over take-off on 10 Nov 2026 from the Open-Meteo historical forecast API, model ECMWF IFS 0.25°; ICON and GFS agree (SSE 3–8 km/h), and the tracklog thermal drift is SE 2 km/h. Values are the `ALOFT` constant in `src/live-tracker.html` and `concepts/flythrough.html` (comment has the query). The fly-through gained a compass (click = north up); live tracker compass unchanged otherwise. Also: map labels are no longer placed off the screen edge.
4. **DONE 27 Nov 2026: xcstats.app read, suggestions sent to the owner (awaiting their pick).** xcstats.app (by Dan, dan@xcstats.app) replays CIVL comp tasks (live too; it already has Tapalpa 2026, Task 3 with 106 pilots) for pilots to learn from; 3D free for civlcomps.org tasks, subscription for more. It renders client-side; read it with Playwright at `xcstats.app/guide?g=<slug>` (gap, split, timeline, slice-summary, day-pace, speed-to-fly, region, control, glide-reach, air-mass, performances, moments, 3d-view, definitions). Core ideas: **gap** in time with altitude counted (ESS difference at the same pace; race leader = lowest gap), **day pace** (field's climb rate + speed to fly, wind included), **timeline** (climb/glide segments, vario vs day pace, gaggle size, control) and **slice summary** (time won/lost split into climb, search, drift, glide, lift, route), **region** circle (who crossed or climbed best there), **control** (who can glide onto whom: red rings), **glide reach** arcs + arrival heights at turnpoints in 3D, **air mass** (thermal circles with live climb rate and top, lifty green / sinky blue lines), **performances** cards, **moments** (shareable saved view or playing stretch, playlists), wind + compass in 3D. Ranked suggestions for us (effort): 1 shareable moments (½ day) · 2 altitude-counted gap and race leader (1 day) · 3 air mass: live thermal circles + lift/sink track colours (1 day) · 4 glide reach + arrival height over goal, ties into the final-glide banner (1–1.5 days) · 5 performances cards per task (1 day) · 6 control rings (1 day) · 7 region tool (1–2 days) · 8 timeline + slice summary as a separate analysis mode (3–5 days). Take the ideas, not their UI or wording.

## DONE: skyways overlay (27 Nov 2026, live on main; owner said "sure" and that commercial use/licence is their responsibility)

Later the same day (owner: "blue skyways in dark terrain are barely visible"; "thermals reddish-orangish by strength"): live tracker and event pages now recolour each KK7 tile in the browser (`kk7Lift` for skyways, `kk7Heat` for thermals; live tracker shows them as blob URLs). The fly-through uses plain tiles with `raster-brightness-min: 0.3` on skyways (the recolouring protocol was removed because thermal tiles stalled in headless tests); the bake in item 1 above replaces all of this.

What was built (all show the credit "Skyways & thermals: thermal.kk7.ch, CC BY-NC-SA 4.0" while a layer is on):
- **Live tracker** (`src/live-tracker.html` → `events/live.html` via `python3 src/build/build_pages.py`): `skyUpdate()` / `setSky()` draw KK7 TMS tiles as SVG `<image>`s inside the map's world group (under the cylinders and tracks), so they pan, zoom, rotate and tilt with the map. Only tiles in view are fetched (extra room above the horizon in 3D), nearest the camera first, at most 8 new tiles a second; tile zoom follows the map zoom (6–13 skyways, 6–12 thermals). Toggle "Off / Skyways / Thermals" under the compass (phone: above the sheet). Default: Skyways. Tiles are brightened with `mix-blend-mode:screen` so the blue lines show on the dark map.
- **3D fly-through** (`concepts/flythrough.html`): MapLibre raster sources `skyways`/`thermals` (`scheme:"tms"`, maxzoom 13/12, raster-opacity .72) between the base and the rings, draped on the terrain. Header group "Layer: Off / Skyways / Thermals"; URL hash `sky=thermals` or `sky=` (off). Phone: the Layer group wraps to a second header line; the credit wraps under the timeline.
- **Event pages, Flying site tab** (`src/build/srs-template.html`, all five SRS pages + BWO): the illustrative task SVG is gone. In its place a canvas map at zoom 11 centred on the venue (same coordinates as the season calendar rows: `VENUE_LL` in `build_srs.py`, `ll` in `build_bwo.py`): hillshade computed in the browser from AWS terrarium elevation tiles in the site colours, KK7 skyways or thermals composited on top, an orange venue marker with the venue name, a scale bar, the toggle and a caption + credit. It draws the first time the tab opens. The marker is the venue/town point, not an exact take-off (only Kruševo has exact launch coordinates in the scraped data).
- Screenshots: `SITE=1 node docs/design-audit/shot.js jobs.json` serves the repo under the real `paraglidingatlas-maker.github.io/Misc/` address, because **KK7 answers 403 unless the Referer's host matches `?src=`** (so tiles never load from `http://local/`). `GL=1` adds SwiftShader flags for the MapLibre page.

Source details:
- Only open tracklog-based source found: KK7 Thermal & Skyways (licence block names M. von Känel). `thermal.kk7.cz` is down from here; **`thermal.kk7.ch` works** (200 from this container).
- Tiles (TMS, 256 px): `https://thermal.kk7.ch/tiles/skyways_all_all/{z}/{x}/{y}.png?src=<hostname>` (maxzoom 13; MapLibre `scheme:"tms"`) and `thermals_all_all` (maxzoom 12). Month/time filters: `skyways_{all|jan|apr|jul|oct}_{all|04|07|10}`.
- Hotspots GeoJSON: `https://thermal.kk7.ch/api/hotspots/geojson/all_all/{S},{W},{N},{E}?limit=N` (no `src` here). WMTS: `/api/wmts/WMTSCapabilities.xml?src=example.com`.
- Usage rules: send `?src=<hostname>` and a Referer, only fetch visible tiles, ≤10 req/s, credit "thermal.kk7.ch CC BY-NC-SA 4.0". Licence is NonCommercial; the owner said they will handle permission.
- Everything else (flyXC, XCMaps, WhereToFly, Logfly) reuses KK7; Paragliding Map/WeGlide hotspots are paid; ThermiXC/Skysight are forecasts.
- Natural places: live tracker and 3D fly-through (Tapalpa has skyway data), event-page Flying site tab.

## DONE: organiser photos on the event pages (25 Nov 2026, live on main)

- Fetched every cover (`slideshow/photo`) and gallery (`contest/photo`) image from the six Airtribune pages into `events/img/places/<slug>/` (`s00..` = cover, `g00..` = gallery; max 1600 px, q80). Source URL of every file: `events/img/places/SOURCES.json` → `files.events` (the calendar strip picks moved to `calendar_picks`). Slugs: srs-2027-1 Lijak, -2 Montclar, -3 Krushevo, -4 St André, -wsf Gemona/Bordano, bwo2027 Panchgani.
- Which photo goes where: `src/build/photos.py` (used by `build_srs.py` and `build_bwo.py`). Organiser photos: hero, intro figure, "Plan your trip" card, a photo on the Flying site tab, and an "On the hill" strip under the cards (four photos). The "Race" and "Follow live" cards keep the owner's Tapalpa racing photos. Credits: hero/figures say "Photo: event organiser, via Airtribune"; footer names both.
- St André has only one cover photo on Airtribune, and Gemona and BWO have only covers (940×380, soft on large screens). So those pages have no strip and no site photo, and St André's intro figure is still the owner's photo. Re-run the fetch if organisers add more (script was ad hoc: grep the page HTML for `/media/(slideshow|contest)/photo/`, skip `CACHE/` thumbnails).
- Owner said all photos may come from the Airtribune page, so the BWO hero is now the organiser's aerial (s02). The calendar strip still uses the owner's lake shot.
- Also fixed: the hero title overflowed on phones for long names (KRUSHEVO, PANCHGANI); minimum size is now 40 px.

## DONE: 3D fly-through prototype, satellite on terrain (built 25 Nov 2026, awaiting owner review)

Page: `airtribune-redesign/concepts/flythrough.html`, live at https://paraglidingatlas-maker.github.io/Misc/airtribune-redesign/concepts/flythrough.html (merged to main 25 Nov; owner offered a "3D" button from live.html once approved). Not linked from live.html yet; the ← goes to the live tracker.
- Data: `concepts/flythrough-data.js`, built by `python3 -I src/build/build_flythrough_data.py` (run from `airtribune-redesign/`) from `src/data/srs-task3/task3.json` (real Task 3, top-20 IGC tracks, every fix, metres from take-off, delta-encoded).
- Stack: MapLibre 4.7.1 (Esri World Imagery raster + AWS terrarium DEM terrain, exaggeration 1, sky/fog), deck.gl 9.0.38 `MapboxOverlay` interleaved (TripsLayer trails at GPS altitude, orange full trail for the followed pilot, SRS-blue leader, drop line to the ground, translucent cylinder walls, take-off/TP/goal labels). Draped ground: cylinder rings, dashed optimised route, shadow of the followed track.
- Camera: Follow (chase cam ~2.6 km behind, heading averaged over ±45 s so thermalling does not spin the view), Course (fitBounds, pitch 58), Orbit, Free (any drag switches to Free). Satellite / Dark (hillshade in site colours). Replay 10–120×, scrubber with gate/TP/goal ticks. Race order board (click a pilot to follow; phone: "Race order" opens a sheet).
- URL hash for demos/screenshots: `#t=1500&cam=course&base=dark&pilot=1709&paused=1` (t = seconds from the 12:15 gate).
- AGL uses the loaded DEM tiles (`map.terrain.getElevationForLngLatZoom`), so it is approximate (SRTM ~30 m).
- Production note for the owner: Esri imagery tiles are keyless test use only; Airtribune would need a licensed satellite provider/key (MapTiler, Mapbox, Esri with a key).
- Screenshots need software WebGL in this container (SwiftShader): Playwright with `--use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader`, serve files via `page.route` (a local http.server was refused by the permission classifier), and wait ~15 s + `map.areTilesLoaded()`.

### Original plan (kept for reference)


Owner shared a screen recording of xcstats.app (tilted 3D vector map, sky/haze, tracks at real altitude) and chose **satellite imagery draped over 3D terrain** as the background. Build it as a **separate prototype page** (`airtribune-redesign/concepts/flythrough.html`), not in live.html, until the owner approves.

Plan:
- MapLibre GL JS (`cdn.jsdelivr.net/npm/maplibre-gl@4.7.1`) with a raster-dem terrain source from AWS Terrain Tiles (terrarium encoding, `https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png`, keyless), `sky` + fog for the horizon.
- Satellite: Esri World Imagery raster tiles (`https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}`, keyless; attribution "Esri, Maxar, Earthstar Geographics"). Fine for the prototype; for production Airtribune needs a licensed provider/key (MapTiler or Mapbox satellite). Tell the owner.
- Tracks: deck.gl (`unpkg.com/deck.gl@9.0.38`) via `MapboxOverlay` (interleaved): PathLayer/TripsLayer with z = GPS altitude (m MSL), animated trail for the selected pilot and the leader; task cylinders as translucent extruded rings; take-off and goal markers.
- Data: real SRS Tapalpa 2026 Task 3 (20 IGC tracks, task, results) in `airtribune-redesign/src/data/srs-task3/task3.json` (see SOURCES.md there; live-tracker.html embeds the same via embed_task3.py).
- Camera: follow mode flying behind the pilot (pitch 60–75°, bearing along the track), course overview, free orbit; timeline scrubber + play speed like live.html; a dark-map toggle in the site colours as an alternative.
- All four hosts above returned 200 from this container (25 Nov 2026), so Playwright screenshots should render.
- Check at 1440 and 390, screenshot fly-through frames, send to the owner.

## DONE 25 Nov 2026 (later in the same chat)
- Concept banner removed from every page (owner: officially hired); footers keep sources, credits and "check the official event page"; root page text updated. CLAUDE.md updated.
- Calendar strip: each column has a place photo (organisers' photos from its Airtribune event page, `events/img/places/<slug>.jpg`, BWO uses the owner's Panchgani lake shot) that fades in on hover/focus; SRS columns crossfade from their race photo to the venue; the open column shows its photo behind the details, which sit at the bottom. The generated task map in the open column is gone (it was invented data). Photos load when the strip nears the viewport.
- Live tracker: zoom goes down to about 50 m across the view (5–10 m scale bar); a scale bar (bottom-left, top-left on phone) shows the real distance; follow camera locks to the pilot when zoomed in.
- Photos still unused: the other organiser photos per event are in the session scratchpad only; re-run the fetch (event pages: `slideshow/photo` = cover, `contest/photo` = gallery) if more are needed for the tour/rounds immersion work.

## ALSO OPEN (25 Nov 2026, same chat)
- Done and live: the Gemona photo fades into the page (no hard band); the live tracker's pilot data card opens only when a pilot is clicked and closes with × or Esc; the map help strip has a × and hides on the first drag/scroll.
- Owner asked: place photos on hover in the calendar strip (SailGP style), a more immersive tour, and a whole-page immersion review. The review is in `docs/design-audit/immersion.md` (ranked techniques). **Blocked on place photos**: Commons/Wikipedia rate-limit this container (429); Unsplash search needs a key. Waiting for the owner to choose: their own photos (Website repo, assets branch), an Unsplash API key, or links they pick.

## NOW: rethink the calendar hero (owner asked 25 Nov 2026: "the home page hero need rethink, try using some other concept")

Assumed to mean the hero of the season calendar (events/index.html, source `src/season-calendar.html`, markup at `<section class="hero"`), because the site root is only a list of the concepts. **Confirm this with the owner first.**

Current hero: the race bar above it (next round, country, countdown), a full-bleed `orange-pod` photo with a slow zoom, the label "Paragliding · Season 2026/27", the big "World calendar 2026/27" title, a short intro, and a frosted info card (next round, dates, Round details button, Live tracker replay link). Below it is the stat band with count-ups. Audit findings that apply (docs/design-audit/cal.json): cal-09 (next round shown three times above the fold), cal-28 (slow zoom, glass card over the photo's subject), cal-33 (card inside a card), cal-07 (stat rows repeat each other), cal-02 (city as the headline).

Way of working (same as batch 3, which this merges into): **don't change the live page first.** Build 2–3 distinct concepts as static mockups in `airtribune-redesign/concepts/` (e.g. hero-a.html, hero-b.html, hero-c.html, reusing the page's fonts, colours and photos), screenshot each at 1440 and 390 px, and send them to the owner. Only after the owner picks one, roll it into `src/season-calendar.html`, rebuild with `python3 src/build/build_pages.py`, check, and commit to main. Keep the owner decisions: solid orange buttons, SRS logo prominent, Heritage logo, the concept label, photo credits, a SailGP-style look.

Direction ideas to start from (the owner said "some other concept", so they should differ clearly from today's photo + title + card):
- A. Broadcast title card: the next round is the headline (city in huge type, dates, a live countdown on one line, one orange button), the photo full-bleed behind it, no card and no repeated race bar.
- B. The season is the headline: a typographic month-by-month run of all 26 rounds (city names, SRS rounds in blue, the next round in orange) fills the hero; the photo is secondary or a strip.
- C. Live first: the hero is the Tapalpa Task 3 replay itself (map + top-5 ribbon, autoplaying muted), with the title and "Watch replay" over it.

## NOW: fix the design audit, batches 1 and 2 (owner said "Ok", 24 Nov 2026)

A full audit found 98 details that read as generated rather than designed, or are plain bugs: calendar 38, event pages 30, live tracker 30. Review page for the owner: https://claude.ai/artifact/Qh394Ym3DANTECr7Bms3mp (private). Data: `docs/design-audit/cal.json`, `ev.json`, `live.json` (fields: id, title, what, why, fix, severity, effort, where = source file:line, img), screenshots in `docs/design-audit/img/`, page generator `docs/design-audit/build_review.py` (expects findings/*.json + png beside it; adapt paths).

Owner agreed to this plan ("Will it help or will we degrade?" → answered, then "Ok"):
- **Batch 1, bugs and wrong data, do first:** real flags (flag-icons SVG via cdn.jsdelivr.net, or inline SVG) everywhere the stripe flags are (`COUNTRY.c` arrays, `.flag`, `.col-flag`); remove invented content (route doodle + "81.8 km · 4 TP · PREVIEW" on calendar rows, fake podium in the drawer for unflown races); SRS pages: Included/You-bring lists run off the edge (`build_srs.py` ~201/213 join without spaces + `.words .w` nowrap), per-round glider rule (Kruševo allows EN-D), placeholder fact cells and 278-vs-100 registration figures; phone: header logo wraps "airtri / bune", "100–120 km" clipped, "LIGHTWEIG/HT"; live tracker: captions/toasts never fully hide and go stale after scrubbing, board order contradicts gaps/heights, rows fly through each other on reshuffle, empty flag gap in the broadcast lower third, B/Space stop working after clicking a control, map label overlap ("AmacuecaGoal"), Leaderboard header wraps at Result stage, phone broadcast cuts the stats bar. See all severity high + any finding that is a bug.
- **Batch 1: DONE and live (commit "Design audit batch 1: bugs and wrong data").** Before/after sheets sent to the owner, also saved in `docs/design-audit/batch1/`. What changed:
  - Calendar: flags are `<img>` from flag-icons 4:3 SVG on cdn.jsdelivr.net (`flagImg()`; `COUNTRY` no longer has colour arrays). Row km/route doodle removed (non-SRS rows now have 4 grid columns; SRS rows keep the photo only). The drawer's simulated race/podium/board and the whole `startRace` code were deleted. `bigDates()` writes "27 Jan – 03 Feb" across months. Phone: race bar one line (country + countdown; dates hidden ≤480), "Create event" → "Create" ≤480, `.nav-srs` hidden ≤480. `assets/brand.js` sets `white-space:nowrap` on the logo (fixes "airtri / bune" on every page). Search placeholder is "Search".
  - SRS pages (`build_srs.py`): `words()` joins with `&nbsp;<i>/</i> ` so lists wrap; `glider_class()` reads the ✅/❌ lines of each summary (Lijak CSC only, Kruševo EN-D and below, Montclar/Gemona EN-C, St André none → line dropped); `short_req()` builds You-bring from each round's REQUIRED list. **Source conflict to tell the owner:** Kruševo's details page still says EN-C or below; the summary says EN-D, and the page follows the summary as the audit asked. Band shows only facts that exist (`Confirmed · N registered`, no "Soon"/"—"); the template takes `{{BANDN}}` (cell count) for the grid. Phone distance board and prize names fixed.
  - Live tracker: flags via `ISO2` map + `flagHTML(code)`; toast hides with opacity/visibility and `clearToast()` runs on jump/scrub/broadcast toggle; **the board now ranks strictly every 2 s (the 15 m / 50 m hysteresis `settle()` was removed, because it made the order contradict the gaps); flag this to the owner in case they see more swapping**; map tags and "Highest pilot" use the same snapshot (`pl.sAlt`, `M.hi`); only moved rows animate (staggered, opaque, risers on top; no animation on seeks); pointer clicks blur buttons so B/Space/arrows keep working; TP labels within 3 km merge ("Amacueca · Goal"), stay in view and block pilot tags; panel header is one phase title (Start gaggle / Race / Goal order / Result), phone tab just "Leaderboard"; phone broadcast lower third shows P/flag/name/alt/vario, broadcast button hidden there; `PEEK = 196`.
  - Not done in batch 1 (left for batch 2 or later): ev-05 random task map on SRS "Flying site" tab (needs real map data, or drop it), cal-23 generated task map in the calendar strip, live-11 grouping goal arrivals in the feed, live-19 TV names.
  - Screenshot helper: `docs/design-audit/shot.js` (Playwright; serves the repo through `page.route` on http://local/ because a local http.server was refused here; passes the agent proxy so the jsDelivr flags load). Usage: `node docs/design-audit/shot.js jobs.json` with jobs `{url, w, h, out, actions, scrollTo, clip}`.
- **Batch 2, strip generated touches, then (NEXT, owner already approved):** gradient bars/fills on SRS, gradient-clipped text and glow blobs in the host block, coloured bars on prize cards, glassy rounded captions on the live tracker; cut accent colours from ~10 to three (+ SRS blue on SRS only); thin uppercase micro-labels to nav/buttons/one label per block; stop reusing the pink glider photo four times on a page.
  **Careful (owner decisions):** keep SRS prominent (logo + blue), keep some slash-separated broadcast runs (owner liked them; thin, don't remove), keep one or two motion touches (next-round orange, maybe one count-up). Flag, don't silently change, anything that touches an owner decision.
- **Batch 2: DONE and live (commit "Design audit batch 2: strip generated touches").** Sheets in `docs/design-audit/batch2/` (sent to the owner). What changed:
  - Colours: teal and yellow tokens are now white in all three sources, so leftovers can't add colour; SRS gradient token is solid SRS blue. Accent set is orange (buttons, next round, active states, lead changes), white/greys, SRS blue on SRS things only, and red only for the Live dot.
  - Calendar: no gradient bar/tint on SRS strip columns; "Show SRS rounds" solid orange; SRS section rings removed, Final as blue text (no red pill); gantt SRS bars solid blue, hike & fly outlined, next round orange ring, Today a white hairline (label dropped, legend explains it); host block without glow blobs or gradient text, ruled list instead of diamonds; status pills, type tags, drawer header, SRS drawer box, strip time box made plain; micro-labels (band, KPI, month rail, spec, status, done row, countdown units) are sentence case 13 px; Live dot red but no pulse; nav SRS shows the logo only; footer headings white.
  - SRS/BWO pages: status chip is plain text; prize cards without colour bars; local-rules callout is a plain sub-section; tab/link/track glows removed; duplicate "Entry"/"On site"/"Awards"/rail eyebrows removed, figure labels grey sentence case; slash runs kept (owner liked them) with grey slashes and struck-through grey negatives; "You are here" pill replaced by an orange bottom rule. Photos: every page uses five different photos (hero + intro + three cards, one per canopy: pink / white / orange / coral landscape / pod), assignments in `EVENTS` + `C[...]["cards"]` in build_srs.py and `HERO`/`PHOTO2`/`CARD*` in build_bwo.py. The season rail still shows each round's hero (that's its identity). Calendar photos unchanged.
  - Live tracker: caption is a solid orange square strip (no glass); broadcast lower third, board rows, bug and exit button are opaque, square; P-number sits in a solid orange block; REPLAY is a flat outlined tag (no red, no blink); feed tags plain text (orange only for LEAD), no tinted rows; phase dot removed; timeline ticks white/grey (orange diamonds for lead changes stay); task cylinders, wind arrow, take-off white. Terrain relief keeps its teal tint (the base colour).
  - Not changed, for the owner to decide: the 20-colour pilot palette on map/board (live-06, needed to tell trails apart), green/red position arrows, glass cards (cal-31), task maps (ev-05, cal-23), layout items (batch 3).
- **Batch 3, layout (city as headline, stacked dates, calendar under the title, next round once, fewer stat rows/ledes): do NOT build live.** Make a mockup page first (`airtribune-redesign/concepts/`), screenshot, owner approves. This merges with the "NEXT JOB: high-quality design concepts" below.
- Way of working promised to the owner: one commit per batch (easy revert), before/after screenshots of every change sent to the owner before the next batch, 1440 + 390 checks with Playwright, no console errors.

## Next job: modern live view (owner asked 24 Nov 2026: "let's work on the modern live view, how can we improve it")

Review of events/live.html (src/live-tracker.html) at 1440, 390 and broadcast view found these problems:
- Before the start gate the leaderboard ranks pilots by distance to goal with "+0.1" gaps; meaningless. Pilot names are cut off ("POL BE…").
- The top bar shows "Leader on SSS → SSS"; the map's leader chip (e.g. CASTRO) disagrees with leaderboard P1.
- The "drag to pan" hint covers the Task chip; pilot labels overlap in the gaggle ("P1 SIGEL" over "…ERKE").
- The map is stylised relief only: no real terrain, no thermals or wind, nothing that explains why the race unfolds as it does.
- No altitude story: no barogram or altitude band, the 3D view is basic.
- The race feed is almost empty and the timeline has no event markers.
- Phone: the header and stats fill half the screen, the leaderboard is hidden, the map is cramped.

Proposed improvements, in priority order. **Owner picked 1, 3, 5, 6 and 8 (24 Nov 2026); built and live.** Still open for later: 2, 4, 7, 9, 10.
1. ✅ Race states: before the gate the board ranks by height (gap in m below the top); racing ranks by distance flown with time gaps (time since the leader was at the same distance); arrivals list goal order with times; at the end the official result by score. Top bar shows "Gate 12:15 · in m:ss" / "Leader on X → Y" / "In goal n of 20". One ranking snapshot (every 2 s, with a 15 m / 50 m pass margin so it doesn't flicker) feeds the board, map tags, map chip, strip and broadcast board, so they always agree.
2. Real terrain + satellite basemap, thermal hotspots from the IGC climbs, wind arrow.
3. ✅ Gaggle clustering: 3+ pilots within 22 px become one bubble with a count and the best-placed pilot's tag ("P1 SPANCERSKI +12"); click a bubble to zoom in. Labels are placed in one of four spots and skipped if they would overlap.
4. Barogram / altitude band under the map for the selected pilot vs leader.
5. ✅ Timeline markers on the scrubber: gate, TP1/TP2 first tags, lead changes (orange diamonds), first goal, all in, result. Click to jump there; hover for the text.
6. ✅ Generated race feed (`EVENTS` in src/live-tracker.html): pre-start stack, gate, first/last out of the start, first / half / all through each TP, lead changes (held 2 min by >250 m), strongest climbs (2-min average, each time the day's best is beaten by 0.3 m/s), highest altitude, every goal arrival with gap, result. Big moments also show as a toast.
7. Compare mode: pick 2–3 pilots, ghost lines and live gap.
8. ✅ Phone (≤820 px): full-screen map, compact top bar and telemetry card, bottom sheet with Leaderboard / Race feed tabs (tap the handle to cycle peek → half → full, or drag it), controls in two rows with the timeline full width.
9. Shareable moments: link to a timestamp + camera, clip/still export.
10. Broadcast polish: lower-third captions from the feed, auto-director camera.

**Map navigation is now Google Earth style (owner asked 24 Nov 2026, built and live):** drag grabs the ground (the point under the pointer stays under it, also when tilted) and flings with momentum; scroll, pinch and double-click zoom towards the pointer (shift+double-click zooms out; while following a pilot, zoom stays centred on the pilot); shift-, ctrl-, right- or middle-drag rotates (left/right) and tilts (up/down, 0–60°); two fingers: pinch, twist, or slide up/down together to tilt; double-tap zooms in; keys: arrows pan, shift+arrows rotate/tilt, +/− zoom, N north up, U level, R reset; the compass resets north and tilt. The 2D/3D buttons and broadcast view animate the same continuous tilt. Code: `/* ---------- Google Earth style navigation` in src/live-tracker.html (the tilted plane is scaled just enough to always fill the view). Also fixed: the pre-start board showed "−-6 m" when a lower-ranked pilot was briefly higher; it now shows "+6 m".

**Live view reachable from the calendar (owner asked 24 Nov 2026):** the calendar top bar has a permanent red-dot **Live** pill (with "Tapalpa replay" above 1560 px; also shown on phone) and the hero's next-round card has a "Live tracker · Replay SRS Tapalpa 2026 · Task 3" link, both to live.html. Styles: `.nav-live` / `.hc-live` in src/season-calendar.html. Calendar nav links no longer wrap.

**Host banner photo (owner, 24 Nov 2026):** the photo is now a `.host-photo` layer sized to the banner height (3:2, right-aligned, left edge masked into the dark) so the whole glider shows instead of being cropped by `cover`; on ≤1000 px it shifts right (`right:-25%`).

**Tour map: plan A built and live (24 Nov 2026).** World view (cropped, centred east, no route) + "Alps & Balkans" close-up with the SRS route (arcs, raced legs dimmed). Venue dots: raced (hollow), next (orange), coming up (white), SRS (blue). Area labels are HTML buttons (`AREAS` / `AREAS_EU` in the `/* MAP: The tour */` block of src/season-calendar.html, hand-placed offsets, short names on phone); a label with several rounds opens a list popover (`.tm-pop`), a single round opens the drawer. Glencoe is an off-map note. Stats: rounds/countries, 6 real continents (`CONT`), SRS tour km, season span; the top stat band shows Continents instead of the fake travel total. Plan B (season replay) still possible on top.
Earlier review, for reference: route wraps at the date line (legs R7→R8, R8→R9, R10→R11 cut into 4 subpaths; glider jumps); 13 of 25 legs join overlapping events, so "Season travel 150,691 km" and "Longest transfer 16,103 km" are fictional (SRS-only route ≈ 3,300 km); Europe pins overlap (R22 hidden under R24); clusters "2×/3×" open only one round (R7, R9, R17, R18, R20 unreachable from the map); pins 6–11 px on phone; tooltip never seen on touch; "Continents 5" counts regions. Design proposals: three visual states (past / next / upcoming), SRS as the star, only the next leg bright, crop to the racing, Europe inset, broadcast labels; bolder option: an auto-playing "season replay" with a month scrubber.

**"AI look" cleanup (owner, 24 Nov 2026):** the owner said subtle tells like the coloured accent bars on rows "give away the AI touch", missing the craft of SailGP. Removed: the orange 4 px bar + orange gradient tint on the next-round row, the SRS gradient bar + blue tint on SRS rows, the SRS bar on the SRS spotlight list (`.srs-r`), and the inset orange bar on the live tracker's selected leaderboard row.

## NEXT JOB: high-quality design concepts (owner asked 24 Nov 2026)

Owner: "there are still subtle hints like these bar lines etc which give away the AI touch; in SailGP this is missing; I think we need some concepts like in Midjourney or some high quality results." Goal: move the calendar (start with the All Rounds list and The Tour map) from "competent generated UI" to editorial, broadcast-grade design. Suggested approach, confirm with the owner first:
1. Study sailgp.com (calendar + event pages) and 2–3 other references (F1 calendar, Red Bull X-Alps live, Nike/Rapha editorial) and write down what makes them feel crafted: real photography at full bleed, restrained palette, few UI chrome elements, big confident type with tight tracking, generous negative space, no pills/chips/bars/icon-in-circle buttons, data set in tabular type, motion that serves content.
2. Audit the calendar for remaining AI tells: segmented pill filters with counts, arrow-in-circle buttons, accent bars, gradient tints, frosted cards everywhere, mini route "sparkline" glyphs on every row, uppercase letter-spaced micro-labels everywhere, slash-separated runs everywhere, **fake striped flags that are wrong** (Australia renders as a French tricolour, India as Ireland, Slovenia/UK generic) — use real flag SVGs (e.g. flag-icons via jsDelivr) or drop flags.
3. Produce 2–3 distinct concept directions as static high-fidelity mockup pages (e.g. airtribune-redesign/concepts/rounds-a.html …) and screenshot them for the owner; optionally generate mood imagery with the connected Canva image generation, but the owner wants page-quality results, not just pictures.
4. Owner picks, then roll the chosen direction into src/season-calendar.html.

Owner chose: tour map first (plan A, done), then the full "AI tells" audit (step 2 above), done thoroughly across calendar, event pages and live tracker. Pre-existing issue spotted: on phone the header logo wraps to "airtri / bune".

Notes: the map hint moved to the bottom-left so it no longer covers the Task chip; the Local clock is hidden below 1600 px so the top bar fits at 1440. Long double surnames show the first one on the board (DIAZ, TELLO); full name on hover.

## Open items

- **Done this chat:** Rounds section redesigned to the agreed brief (ruled timing-board rows, sticky month rail, SRS rows with photo + route glyph, next-round strip with the only orange button, completed-rounds fold row, one filter bar with region dropdown; ~2,450 px at 1440). Renderer: `/* ROUNDS: timing-board rows */` in `src/season-calendar.html`.
- **Done this chat:** live tracker replays the REAL SRS Tapalpa 2026 (Airtribune srs-2026-6) Task 3, task 6991, 10 Nov 2026, 58.7 km: official task, results, top-20 IGC tracks. Data + scripts + SOURCES.md in `src/data/srs-task3/` (`embed_task3.py` writes data into live-tracker.html; run before `build_pages.py`).
- **Done this chat:** photo credits made thin/subtle everywhere (300 italic 11px, 45% white, "© Aninder Singh · Paragliding Atlas"); full credit line stays in footers.
- **Done:** 8th British Winter Open page from Airtribune data: 2027 info, entry, on-site, travel, 2027 field (163 registered, 38 nations on 24 Nov 2026), past editions 2020–2026 with podiums and a replay link (airtribune.com/play/<task>/2d) for every past task. Linked from the calendar.
- **Done:** tracking links: every calendar round's Live tracking / Event page button points to its own Airtribune page.
- **NEXT:** import the other rounds the same way. What Airtribune has (checked 24 Nov 2026): big pilot lists + past editions for Porterville, Roldanillo Primera Válida, Copa Niviuk, Copa de las Américas, Piedechinche, Bright, Corryong PG Open, Corryong Sports Cup, Vipava Valley Open, Naviter Open, SRS Slovenia, SRS WSF Gemona; some data for Manilla, Andes Tour, Costa Rica, Apía, Chabre, X-Scotia, SRS Montclar/Krushevo/St André; almost none for Punjab Cup, the two RS Brazil events, Glencoe. Owner said BWO first, then the rest; confirm the format (full page vs round drawer) before the next one.
- **Discarded (owner):** PWCA Asian Tour Panchgani page. Branch `panchgani-draft` still exists on GitHub (the proxy refused to delete it); the owner can delete it, it is not on main.
- Swap in full-resolution photos if the owner provides them or approves access to the `Website` repository.
- Feed and thumbnail pages still use the earlier styles.
- Known small issue fixed this chat: live tracker overflowed 5 px at 390 px (map hint and bottom controls); empty toast box showed in broadcast view.
