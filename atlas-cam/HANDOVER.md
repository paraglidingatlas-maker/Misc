# Atlas Cam: handover

Product concept by Aninder Singh / Paragliding Atlas: a paragliding "dash cam", the black box for paragliding.
Chat series: **Paragliding dash cam** (chat 1, 29–30 Nov 2026), **Paragliding dash cam 2** (30 Nov–9 Dec: contact on deck, credits removed, mockup v3, wordmark, deck audit), **Paragliding dash cam 3**, and so on.

## Live links (private claude.ai artifacts; owner shares from each page's Share menu)

- Concept doc: https://claude.ai/artifact/H96GgzMsnGynTwXKDDAJ5e
  Tabs: Pitch · Versions · Appendix · Practicalities · Supplier brief.
- Camera brief for the market researcher (first draft, 9 Dec, chat 3): https://claude.ai/artifact/4fSqyyozcWyyitNqGvHq5o
  Off-the-shelf search only: what we want, V0 spec, V1 target spec, reply table. No researcher guide (owner: keep it simple).
- Investor and partner deck (28 slides): https://claude.ai/artifact/RQ3QDQHCL6917eU4CbxQbe
- Canva product mockups: https://www.canva.com/M/MAHcUkXKbq8 (first) and https://www.canva.com/M/MAHcUsxKZVY (flat magnetic back, straighter plastics).
  Third try (30 Nov, from the logo alone, front + magnetic back): https://www.canva.com/M/MAHcW4ufGIw

## Sources in this repo

- `atlas-cam/logo/`: final logo, SVG and transparent PNG, white (dark backgrounds) and dark (light backgrounds).
  `build/hud.js` regenerates them with Playwright (`cd atlas-cam/logo/build && node hud.js`); `arc_path.txt` is the Atlas arc traced from `airtribune-redesign/concepts/img/atlas-logo-dark.png`.
- `atlas-cam/logo/wordmark/`: official wordmark (owner, 30 Nov): "ATLAS  CAM" in Michroma (ATLAS paper/ink, CAM orange #E8661C, wide gap), tagline "● PARAGLIDING DASH CAM" in Lexend Exa 300, red REC dot #FF3B30. PNGs: wordmark and lockup (arc mark above), white (dark bg) and dark (light bg). Rebuild: `cd atlas-cam/logo/wordmark && node build.js`.
- `atlas-cam/deck/project/`: deck source (Slides artifact type: `deck.json`, `deck.css`, one HTML file per slide).
  To republish: Artifact publish with `url` = the deck link, `root` = `atlas-cam/deck`, `file_path` = a changed file.
  Images are uploaded assets in the deck (`/_blob/<id>`); local originals are in `airtribune-redesign/events/img/` (owner's SRS Tapalpa photos) and `.../events/img/places/srs-2027-*` (organisers' photos, credited "via Airtribune").
- `atlas-cam/mockup/`: approved third mockup (transparent PNG, full and deck crop). On deck slide 9 (`device`) as asset `/_blob/f853f267e307249a7ed76a4e58d78e88`.
- `atlas-cam/deck/task3-track-path.txt`: SVG path of a real SRS Tapalpa Task 3 track used as a line motif.

## Decisions the owner made

- Name: **Atlas Cam** (working name; trademark check before suppliers see it).
- Single-purpose device, one compact cockpit unit, one lens; no front view; not built into a tracker.
- Versions: **V0** pilot run on a white-labelled existing camera (~150 units, ~$20k–50k est.) · **V1** purpose-built dashcam
  (1440×1080 at 100 fps, step-down 60 fps / 720p when hot, magnet on = recording, 6 h + external power, 128 GB, G-sensor lock,
  signed files, sealed IP68, breakaway clip, event dock) · **V2** smart recorder (take-off detection, 1 kHz synced IMU, cloud and
  collapse flags, 8 h) · **V3** full flight data recorder (240 fps triggers, 2–3 cameras, live alerts, broadcast).
- Storage rule: normal flights overwrite oldest first; flagged flights protected until downloaded; never stop recording.
- Events: pilots collect units at briefing, dock overnight; footage offloaded only when needed, otherwise overwritten next day.
- Deck layout rules (audit, 30 Nov): small arc logo `.pin` in the same top-right spot (x 1552, y 48, 240 px) on every slide except cover and close; white on dark slides, dark (`/_blob/6f9cfbad6522e093dc92405b6f168229`) on light; photo credits pinned as one footer row (`.credit`/`.creditdark`, bottom 56 px). Slide 9 stacks the pin above the wordmark.
- Wordmark: based on the Canva mockup's "ATLAS CAM" text, current logo colours added; used on cover, slide 9 (top right) and close (CSS `.wm-*` in deck.css).
- Logo: the Atlas arc unchanged, no letters, a drawn camera lens with viewfinder-style HUD (segmented side bars, bracket winglets,
  dotted horizon, red REC dot) centred under the arc.
- Product shape: like the logo with small variations; flat magnetic mounting surface; mostly straight plastic parts to cut cost.
- Deck: investor-first, partner value included; gradients, photos, minimal text; motion light.
- Founder line in the Pitch tab mentioning Airtribune work: approved (30 Nov).
- Third Canva mockup (MAHcW4ufGIw, from the logo alone): approved (30 Nov).
- Deck: no credit line on the owner's own photos (30 Nov); organisers' photos keep "Photo: SRS event organiser, via Airtribune".
- A friend in China will approach suppliers with the Supplier brief tab (send that tab only, after an NNN agreement).

## Open items

- Deck closing slide: owner's email and phone are in the published deck (30 Nov). The repo copy keeps [email] · [phone] because this repo is public; republish `close.html` from the published copy, not the repo one.
- Estimates marked "≈ … *" (raise ≈ €250k for ≈ 15 %, use of funds, prices, milestone) wait for market research and supplier quotes (owner: leave pending).
- Possible next: HUD lens-flare streak on photo slides; thinner logo side bars.
- Slide 9 labels (heat plate, tether loop, connector, clip) are not visible in the mockup; owner may want them trimmed or a mockup that shows them.

## Next job (owner asked 9 Dec, chat 2 → 3)

Owner wants a short brief for a person doing market research, who will show it to camera makers and manufacturers so they can propose solutions.
Proposed in chat 2 (owner to confirm before building):
- **Manufacturer brief** (external, 2–3 pages, shared after an NNN agreement): what Atlas Cam is, mockup v3 and wordmark, V0 ask (white-label an existing camera: which models could work), V1 target spec as must-have / nice-to-have, operating conditions (cold, wind, vibration, sun, 6 h), quantities (≈150 / 500 / 2,000 a year), firmware asks (start on magnet, loop recording, G-sensor lock, signed files, step-down when hot), and the questions they must answer (unit price at MOQ, tooling, lead time, firmware access, certifications, samples). No investor figures or raise.
- **Researcher guide** (internal): who to contact (action-camera ODMs, dashcam makers, body-cam makers, mostly Shenzhen), what not to disclose, the NNN step, and a quote comparison sheet to fill in.
- Format: Claude Doc (exports to PDF/Word). Build it from the concept doc's existing **Supplier brief** tab (https://claude.ai/artifact/H96GgzMsnGynTwXKDDAJ5e) rather than from scratch.
