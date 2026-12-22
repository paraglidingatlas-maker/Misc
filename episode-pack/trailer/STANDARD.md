# Podcast trailer standard (Paragliding Atlas)

The owner's agreed recipe for episode trailers. Agreed on 3 Dec 2026 after three versions of the
first trailer; version 3 was accepted as the standard.
Follow it as written: every rule below fixes something the owner had to send back.

**Privacy:** this repo is public. Never put episode material here: no transcripts, quotes, clip lists or
edit lists. Episode work stays in the chat; when something must be saved (a handover note, an edit list for a new chat) it goes
in the episode's private Drive folder `Paragliding Atlas Episodes/<slug>/`.

## The episode drill (owner, 3 Dec 2026: the template for every episode)

**Deliverables per episode (owner, 13 Dec 2026).** "You check" = the only approvals needed.
1. Before the edit (raw recording): sections list, cut list, CapCut prompt.
2. Trailer kit (~90 s unless agreed): paper script with lines, timings and length (you check) → voice cut,
   transparent text/graphics/end-card MOV, SFX track, suggested music bed (all at 0:00 in CapCut).
3. YouTube kit: titles, description, chapters, tags, pinned comment, corrected .srt.
4. Two Canva thumbnails: 3 headline options (you check) → YouTube 16:9 + square cover, watermark-checked.
5. Overlay file (after the final edit): timetable (you check) → preview reel with sounds (you check) → one
   transparent file of the exact media length with SFX on its own track, the two newsletter timestamps, and a
   private download link (owner deletes the repo after downloading).
Needed from the owner: raw recording or transcript; final edit file + exact length (h:mm:ss:ff); a good guest photo;
music and SFX in the Drive "Overlay Kit". Any single item can be ordered on its own.
The owner hands over an episode (raw video or a link) and nothing else. Run these steps in order without being asked.
Only stop where it says **owner checks**.
1. **Transcribe** with word timings (`trailer.py words`).
2. **Sections.** List the episode's topic sections in chat: start and end time, a one-line topic, and a keep / trim / cut note.
3. **Cuts.** List every cut needed in chat: start and end time, and why (dead air, false start, repeat, tangent,
   off-the-record, tech trouble, sponsor or name to check).
4. **CapCut prompt.** Write one ready-to-paste block for the owner's CapCut edit: the cut list in CapCut timecode
   (MM:SS or HH:MM:SS), the section order, and which Q&A blocks to export as one file for the trailer.
   **Owner checks** steps 2–4 in one go, then edits in CapCut and sends the export back.
5. **Trailer** by the recipe below: paper script (**owner checks**), render, one batched feedback round.
6. **YouTube kit** (episode-pack skill, Pass 1; Pass 2 after the final edit). Then optional extras: 9:16 vertical,
   release date on the end card.
6b. **Episode overlays** (owner, 4 Dec 2026, final). Board: https://claude.ai/artifact/QrJq9MzrGedW9wGDkw42Mp
   (page "Final set"). Style: **A layout + C fonts + a hint of B's dark**.
   - **A layout:** a short red→orange bar (64×4 px at 1280 wide; #E3120B→#FF6A00) above a white name in capitals,
     with the role underneath.
   - **C fonts:** Michroma for names and headlines, Barlow Condensed 600 (letter-spaced capitals) for labels.
   - **B's dark:** a short fade behind every text block, strong enough to read on any background but **never reaching a
     face** (owner, 4 Dec: a 450 px fade darkened half the face, rejected). At 1920×1080: name bars rgba(12,12,13,0.8) at
     the bottom edge → 0.55 at 45 % → 0 over **250 px**; section marker the same from the top over 200 px; Patreon the same
     over 250 px, only across the centre (x 560–1360, soft sides). No extra radial tint. Never a solid box.
     Names must fit inside their own half; shrink the font for long names.
   - **Update (owner, 13 Dec 2026): no centre divider at all.** Edits now cut between split screen and full-screen
     shots, and the line ran through faces. Name bars are layout-aware: under their own person on split screen,
     bottom left on a full-screen shot of that person (`layout.py` finds the layout per frame).
     **Every overlay is checked against the frames it covers** before delivery: an automatic per-frame face check
     over its whole duration (move or re-time anything that touches a face), then contact sheets of each overlay's
     start, middle and end frames that Claude looks at.
   - **Update (owner, 13 Dec 2026): sporty look and motion.** Style "3 with the fonts of 4": names and headlines in
     skewed (-8°) solid blocks (first word on the red→orange gradient, second on white with dark text), Michroma for
     names/headlines, Barlow Condensed 600 letter-spaced capitals for labels; section marker = a big outlined
     orange number plus "CHAPTER 02 / 06" and the topic. Every overlay **animates in element by element** (blocks wipe
     in, text slides in behind them, labels rise last, about 0.7 s) and **slides left and fades out** (0.4 s).
     Build it as HTML, capture transparent frames with Playwright (pause all CSS animations and set `currentTime`
     per frame), then encode. A wrapper that animates `transform` must be `position:absolute; inset:0`, or
     bottom-anchored children vanish.
   - **Sound effects (owner, 13 Dec 2026, rule for every overlay workflow):** whooshes/swishes from the owner's Drive
     on overlay entrances (and a soft one on exits), well under the voices (entrances about 3–8 dB, exits about 10 dB
     below speech), on their **own audio track** in the overlay file so the owner can change them in CapCut.
     **Sound effects only in the first 10 minutes; after 10:00 every overlay is silent.** **All the important
     calls to action (subscribe, newsletter, Patreon) must appear at least once in the first 10 minutes**, with sound;
     later repeats follow the timing rules below, silently.
   - **Newsletter L-bar placement (owner, 13 Dec 2026):** only during **one uninterrupted full-screen shot of a
     single speaker** (normally the guest) lasting the whole 15 s plus margin, so a cut never happens while the
     video is shrunk. Find candidates with `layout.py`, then confirm no cut with ffmpeg's scene score and a frame check.
   - **Overlays with a QR code stay longer and move slower (owner, 13 Dec 2026):** Patreon (now with its own QR to
     https://www.patreon.com/ParaglidingAtlas, arrows, scan line and a Pro-style phone; wording "Like the show? / You can
     support it here") shows for **15 s**; the newsletter L-bar for **20 s**. Their entrances take about 1.2 s and exits
     about 0.8 s, never rushed. The scan line sweeps 3 times and then disappears, so the code reads cleanly; test every
     QR with OpenCV on rendered frames before delivery.
   - **Update (owner, 13 Dec 2026, Sebastian Ospina episode): logo and chapter markers.** The **logo** (top right)
     enters with a **tesseract**: an orange wireframe 4D cube spins in, collapses and the logo opens out from its
     centre with a soft flash (about 1.4 s); it **fades out** (0.8 s) instead of sliding. It stays **about 90 s**, then
     is off for about 75 s, all episode long, starting at about 0:30. It may share the screen with name bars,
     Subscribe and chapter markers, but stays at least 10 s clear of Patreon, the newsletter L-bar and the end card.
     **Chapter markers move to the top left.** The first Subscribe may sit 3 s after the guest's first name bar
     (instead of 20 s) to keep it near 1:20; the chapter-02 marker then moves later within the host's question.
   - **Lessons from the first full overlay file (13 Dec 2026).** Tools: `episode-pack/overlays/v2/` (README there).
     Sounds the owner picked: name bars = Epidemic "Swooshes, Whoosh, Low, Short 01" in and out; Subscribe = only a
     click on each cursor click; logo in = cinematic whoosh + hit + low boom, out = short swish; every sound at about
     65 % of the first level tried (owner: "too distracting"). Long whooshes must be cut short (a 7 s tail screeched).
     Keep the sound-effect files in the Drive "Overlay Kit", not in an episode folder. Chapter markers top left
     touched the guest's head on split-screen shots: next time check that before rendering and propose a fix.
     Delivery: private repo + Git LFS (releases are blocked), then the owner deletes the repo.
   - (Superseded 13 Dec) A **permanent thin red→orange divider** (one plain straight 4 px line at x 958) runs down the middle of the split.
     No wavy contour lines: over real footage they looked like a glitch (owner, 4 Dec). The line fades out behind the
     bottom-centre text (Patreon, subscribe) so it doesn't cut through the words.
   - The **section marker** goes **top right** ("02 / 06" plus the topic). It shares the corner with the logo, which
     is fine because only one overlay shows at a time.
   - **Patreon line: bottom centre** over the split (owner, 4 Dec). It reads "Support the podcast",
     "patreon.com/ParaglidingAtlas" and then "LINK IN THE DESCRIPTION", over a subtle radial dark gradient. The newsletter QR uses the full Google
     Form link and has "Link in the description" printed under it.
   Episodes are a constant host/guest split screen, so nothing covers a face. Each name bar goes under its own person.
   The Atlas logo stays **top right** (owner, 4 Dec). **Subscribe** uses the owner's own animation
   `YT_Sub_Animation.mov` from now on: 1920×1080, 25 fps, 7 s, transparent qtrle. It shows a YouTube bar
   (Like / Subscribe / bell clicked) centred in the frame. Subscribe moves to the **bottom centre**, over the split, slightly smaller (owner, 4 Dec).
   **Delivery (owner, 4 Dec):** the owner only wants **one transparent overlay file** to drop on his CapCut timeline at
   0:00. **Ask for his final media length (h:mm:ss:ff) and make the file exactly that long**, with the end card in the
   last 20 s; never take the length from the transcript (it ends at the last word, and his media ran 1½ min longer).
   **Before sending, composite every overlay type over real frames of the episode** (pull frames from his video with
   ffmpeg) and look at them at full size: shading must stay off faces, the centre line must sit on the split. Build it on the **raw recording timeline** from the raw transcript (.srt); ask him for nothing else. He then
   cuts across all tracks at once, so the overlays stay in sync. The newsletter L-bar is a separate 15 s clip with its
   two timestamps. Assets: the subscribe animation is on Drive at "Overlay Kit/YT_Sub_Animation.mov" and the logo in
   "Overlay Kit/atlas_overlay_kit/assets".
   **Timing rules (owner, 4 Dec; the pattern for every episode):**
   - **One overlay at a time, never two together**, with at least 3 s of clear screen between any two. The thin centre
     divider stays on throughout, except during the two newsletter slots (the video is shrunk there).
   - **The first 10–15 min are busy on purpose:** that is when most viewers decide to stay.
   - **Name bars** (~6 s, each under its own person): host at ~0:04, guest when they first speak, then alternating
     about every 1–2 min (host while the host talks, guest while the guest talks) until ~14 min, about 8 in all.
     Both once more near the midpoint, clear of any section marker.
   - **Section markers** (top right, ~6 s) at each chapter start from chapter 02, nudged to the host's question.
   - **Subscribe** (owner's animation, bottom centre, 7 s): first at ~1:20. Each following gap is ~1.4× the previous
     one, ±15 % random, starting from a ~3½ min gap (e.g. 1:20, 5, 9½, 17, 26, 40, 59, 83 min). At least 20 s clear of
     any other overlay. None in the last 2 min.
   - **Patreon line** (bottom centre, 15 s with QR, see above): **twice in the first 10 min**, plus once in each half of the rest of
     the episode (4 in all), always during a long guest answer. No place tags, fact chips or route line.
   - **Newsletter L-bar:** twice in the first 10 min (see below).
   - **Logo** (top right, ~8 s) about every 2–3 min, at least 25 s clear of any other overlay.
   - **End card** for the last 20 s.
   - Before rendering, post the full appearance timetable (time, what, where) for the owner's OK.
   **Newsletter L-bar** (owner, 4 Dec): a cricket-style squeeze-back. A red-orange L fills the left and bottom: on the
   left "FREE NEWSLETTER", the QR code and "Link in the description"; along the bottom "SCAN TO JOIN MY NEWSLETTER". It is a
   transparent MOV with the top-right 77.5 % left empty. The **owner shrinks the video himself** in CapCut to fit the hole.
   It shows **twice in the first 10 minutes**, 20 s each (owner, 13 Dec 2026). The owner does **not** mention the newsletter
   on air, so pick the two slots yourself: one around 3–4 min and one around 7–9 min, both during a long guest answer
   (a calm stretch, not a section start, punchline or emotional peak), clear of every other overlay. Give the owner both
   timestamps, so he knows where to place the clip and shrink the video. Sign-up form (in the QR): https://docs.google.com/forms/d/e/1FAIpQLSco1Z6NKAtOLNK9s7k2UyuzKRbvr5cpMfDEGQ2rvhfMrFa5XA/viewform
7. **Two thumbnails, every episode** (owner, 3 Dec 2026). Both are made in Canva from the owner's templates. With the
   Canva connector, copy the template, then swap only the guest photo, the headline and the name. Keep everything else.
   - **YouTube thumbnail**, 1280×720, Canva design `DAHV6ktrqSU`: a red-to-orange background, and the guest cut out on
     the right (background removed). On the left a 2–3 line headline in heavy white capitals on black boxes, with one
     word or phrase in white on no box. Bottom left: the guest name in a rounded pill with a mic icon. Bottom centre:
     the Atlas arc logo. A footer strip reads "New Episodes Every Week · www.paraglidingatlas.com · Streaming On" plus
     the platform icons.
   - **Square cover art** (podcast platforms), 3000×3000, Canva design `DAHGf8Lbkx0`: a red background with a faint
     repeated ATLAS logo pattern, the guest cut out and centred, a dark fade at the bottom, and the guest name in big
     white letters.
   - The headline is the episode's big idea in 3–5 words, taken from the guest's own line where possible. Offer 3
     headline options in chat. Use a sharp, well-lit guest photo: ask the owner for one, or use the best video frame.
     **Owner checks** both before they are used.
   - **Watermark check (4 Dec 2026):** the account has no Canva Pro, so paid elements in the templates export with a
     faint "Canva" watermark. In the YouTube template that is the hexagon name pill and a large hidden decoration; in
     the cover it is the bottom fade. Replace them with plain shapes (a rounded pill with a #9EFF1F outline; stacked black
     bands for the fade). Background removal is also Pro-only, so cut the guest out locally. Always zoom into the
     exported file before sending it.

**Where the work lives:** in the chat. Section lists, cut lists, CapCut prompt, paper script and edit list are posted in
the chat and carried forward from there. Nothing is saved to Drive or anywhere else unless it is needed at that moment
(for example a handover note when the chat gets long, or a file too big for the chat). Episode material never goes in this repo.

## The look and sound the owner wants
- **Style:** Diary-of-a-CEO-like tension. It is mostly the **guest**, with pauses, silences, reactions and music
  changes in between. **Never** a question → answer → question → answer ping-pong. The owner rejected that as
  "repetitive" with "cuts abruptly appearing".
- **Host questions:** 3 or 4 at most. Most are heard **over the guest's listening face**. Same moment in the
  recording, other half of the frame.
- **No subtitles** (owner, v3). Only two cards, both white Inter on black: the guest's name after the cold open,
  and an end card with the name, "PARAGLIDING ATLAS PODCAST · FULL EPISODE COMING SOON" (or the release date).
- **Music sits well under the voices.** Version 2 was "a bit too loud in a lot of places". Use v3 levels: music
  volumes about 0.3 (Tension-type beds), boosted quiet intros about 1.4, plus sidechain ducking
  threshold 0.012, ratio 8. Final loudness −14 LUFS, true peak −1.5 dB.
- **Words never get clipped,** neither at the start nor at the end. This was the owner's main complaint in
  v1 and v2.
- **Length** about 85–90 s, in 16:9. A vertical 9:16 version is optional (ask).
- **Framing:** the 4:3 speaker window from the Riverside side-by-side layout, scaled to 1440×1080, on a dark
  blurred copy of itself. Slow push-ins (1.0→1.08) on emotional lines, static punch-ins (1.13–1.2) on punchlines
  and to hide jump cuts.

## Lessons from the owner's own final cut (13 Dec 2026): these override the six acts below where they differ
The owner re-cut a 3:45 trailer of Claude's down to 92 s. He kept Claude's first 13 shots in Claude's order and
dropped the whole second half. What he wants from now on:
- **Length: one tight cut of about 90 s first.** Length is set per episode at the paper-script stage (Claude proposes
  a number, the owner confirms); a longer version is only an optional extra. Never deliver over 2 min unasked.
- **Four beats, not six acts:** hook (cold open, then the name card) → who the guest is / why he does it → the big
  debate (the episode's main argument, 2–4 lines) → drama plus a **tease line as the ending** ("I'll tell you
  something…") followed by a big hit and an animated **SUBSCRIBE** end card (in the Atlas orange and fonts). No
  mid-sentence hard cut to black.
- **Emphasis text, not subtitles:** bold on-screen text on the 4–6 strongest lines only (one style per trailer;
  the owner used bold capitals, typewriter and word-by-word red highlight).
- **One graphic beat** under the biggest question (glitch text of the key words, question marks on black, 4–5 s).
- **Host on camera for his questions** (full screen), not only over the guest's face.
- **One steady music bed**, no dead stop; whooshes on the transitions and the graphic beat; one big hit at the end
  (keep its peak under −1 dB).
- **Fast workflow (owner, 13 Dec):** paper script with timings and the proposed length (owner OKs in one message)
  → Claude delivers a **trailer kit** for CapCut, not a finished film: (1) the voices-only cut at the agreed length,
  (2) one transparent MOV with the emphasis text, the graphic beat and the end card, timed to the cut, (3) a
  sound-effects track (whooshes, hits) on its own, (4) a suggested music bed. The owner stacks the four at 0:00,
  swaps music or sounds by taste, and exports. Target: under an hour of his time per episode.

## Structure (six acts, about 88 s)
1. **Hook (0–11 s), no music.** The guest's strongest "big idea" line from a fade-up, a 1 s silent hold on his
   face, then the payoff line. Then a **boom** and the name card on black, and the music starts.
2. **Curiosity (about 18 s), low tension bed.** 3 to 5 short guest punchlines, one host question over the guest's
   face, a funny or absurd answer, and a host reaction ("damn") as release. Whooshes go into topic changes.
3. **Turn (about 10 s).** The **music stops dead**. A real 1.4 s silence on the guest's face (a muted
   listening shot), then the host's quiet "big" question and a short, raw guest answer.
4. **Emotion (about 12 s), soft music swelling from near-silence.** The personal story, and one shot of the
   host listening while the guest's voice continues (J-cut). End with a 1 s dip to black.
5. **Build (about 17 s).** A riser whose peak lands on the **track's drop**, and the drop lands on the first
   fragment. 5 or 6 fragments of 1–4 s each, ending on the strongest line, then a **boom** and the music cut.
6. **Cliffhanger (about 12 s), low drone.** The host's last question over the guest's face, then the guest's best
   story, **hard-cut to black mid-sentence just before the payoff**. 1.6 s of silence, then the end card with a
   boom.

## How to cut (exact steps)
1. **Material.** The owner exports Q&A blocks as one file from CapCut (1080p, H.264), or sends the raw video,
   plus Epidemic Sound tracks and SFX. Everything goes into the episode's Drive folder. The Drive connector
   cannot fetch files over a few MB. Ask the owner to set the file to "Anyone with the link" (Viewer), then
   download it with `curl -L "https://drive.usercontent.google.com/download?id=<FILE_ID>&export=download&confirm=t"`.
   Afterwards ask them to set it back to Restricted: the connector cannot change sharing on their uploads.
2. **Word timings, never caption times.** Auto-captions are about 0.5 s off, and v1 clipped words because of
   them. Run `trailer.py words` (faster-whisper `medium.en`; about 10 min for 13 min of audio on 4 CPUs).
3. **Choose lines, then write a one-page paper script** of the six acts: each line and what the music does.
   Send it to the owner and get one "go" or one batch of changes **before rendering anything**.
4. **Confirm every cut point by ear-proxy.** `trailer.py probe T…` prints the speech level every 30 ms. Speech
   sits around −20 to −30 dB and real pauses around −50 to −75. Rules:
   - The in-point goes in the dip just before the first word. The out-point goes in the dip after the last
     word, not at the word timestamp.
   - When the speaker runs straight into the next word with no dip, end about 0.1 s after the word and set
     `fade_out: 0.12` (v3 fix for "…to be a good person").
   - Short host interjections ("damn", "wow") have unreliable word times. Probe ±1 s and take the whole
     voiced stretch (v3 fix: the "damn bro" had been cut short).
   - Lines that straddle a CapCut block boundary are damaged. Don't use them.
   - Mid-line "uh"s can be cut out by splitting the line into two shots.
5. **Music.** Analyse each track (loudness every 4 s, and librosa onsets to find the drop, e.g. "Tension 5"
   drops at 58.28 s). Use `land_at` to put the drop on the first build fragment. Mixing tracks is fine. A quiet
   intro of a track works as the emotional bed.
6. **Write `trailer-edl.json`** (format below), run `trailer.py render`, check about 10 frames in one contact sheet
   and the per-second music level (silent where it must be silent). Then send the MP4 to the owner in chat. The
   Drive connector cannot upload a video that size.
7. **One feedback round,** batched in one message. Post the final EDL in the chat; save it to Drive only if a handover needs it.

**Layout-aware trailers (13 Dec 2026, Sebastian Ospina episode):** when the edit mixes split and full-screen shots,
use `render_layout.py` + `layout.py`: one person per shot, 2.39:1 bars, warm grade, light grain. The owner may take
a **voices-only** version and add music and SFX himself in CapCut; the end can be a plain black screen with no card.
The chat only accepts files up to 400 MB: send a 12 Mbps copy (`-crf 19 -maxrate 12M -bufsize 24M -tune grain`).

## Tools: `trailer.py`
```
python3 -m venv venv && venv/bin/pip install faster-whisper soundfile librosa
venv/bin/python trailer.py words  <video.mp4> --work <dir>      # words.json, words.txt, env.npy
venv/bin/python trailer.py find   --work <dir> "phrase to find"
venv/bin/python trailer.py probe  --work <dir> 66.99 74.30       # levels around cut points
python3 trailer.py render <trailer-edl.json> --work <dir> --out trailer.mp4 [--assets <dir with video+audio>]
```
`render` reuses `env.npy` from `--work` to level every shot's speech to the same loudness, so run `words` with
the same `--work` first. Each music and SFX layer is rendered to its own file before mixing: putting them all in
one ffmpeg graph leaked sound into the silent "turn".

### EDL format (`trailer-edl.json`, private, in Drive)
```json
{
  "source": "blocks.mp4", "regions": {"G": [0, 0], "H": [960, 200]}, "region_size": [960, 720],
  "subtitles": false, "lufs": -14, "duck": {"threshold": 0.012, "ratio": 8, "attack": 10, "release": 450},
  "shots": [
    {"a": 60.66, "b": 66.99, "view": "G", "zoom": [1.0, 1.07], "text": "for the paper script only"},
    {"a": 82.60, "b": 83.55, "view": "G", "zoom": [1.07, 1.075], "mute_until": 99999},
    {"black": 1.9, "title": "GUEST NAME"},
    {"a": 395.60, "b": 403.27, "view": "G", "zoom": [1.0, 1.1], "mute_until": 397.02},
    {"a": 540.90, "b": 542.16, "view": "G", "zoom": [1.2, 1.2], "fade_out": 0.12},
    {"a": 709.90, "b": 717.68, "view": "G", "zoom": [1.04, 1.14], "hard_cut": true},
    {"black": 4.2, "title": "GUEST NAME", "sub": "PARAGLIDING ATLAS PODCAST  ·  FULL EPISODE COMING SOON"}
  ],
  "music": [
    {"file": "track.mp3", "from": 4.2, "start_shot": 3, "end_shot": 11, "volume": 0.30, "fade_out": 0.12},
    {"file": "track.mp3", "from": 56.9, "land_at": {"shot": 21, "track_time": 58.28},
     "end_shot": 27, "volume": 0.34, "fade_in": 0.5, "fade_out": 0.08}
  ],
  "sfx": [
    {"file": "builtin:boom", "shot": 3},
    {"file": "riser.mp3", "shot": 21, "peak": 2.7, "volume": 0.5},
    {"file": "whoosh.mp3", "shot": 9, "offset": -0.35, "trim": [0, 0.8], "volume": 0.5}
  ]
}
```
- `view` picks the speaker window: `G` is the guest (left half), `H` the host (right half). A host question
  shown over `G` gives the guest's listening face at the same moment.
- `mute_until` is a source time: the picture plays and the sound starts there. Use it for silent holds.
- Music `start_shot` / `end_shot` are shot indexes, with optional `start_offset` / `end_offset` in seconds.
- SFX: `anchor: "end"` uses the shot's end. `peak` is where the loud part sits inside the SFX file, so the peak
  lands on the anchor.

## Before sending, check
- [ ] Paper script approved by the owner.
- [ ] Every in and out point probed: no clipped first or last word.
- [ ] Turn silence and pre-end-card black are truly silent (per-second music level shows −inf).
- [ ] Music well under the voices. Loudness −14 LUFS.
- [ ] No subtitles. Name card and end card present.
- [ ] Contact sheet of about 10 frames looks right (framing, zooms, cards).
