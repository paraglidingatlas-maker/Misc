# Newsletter Hub: handover

Newsletter work for Paragliding Atlas lives in the **Newsletter Hub** chat line, not in the website chats.
Chat 1 was a Cowork chat ("Newsletter Hub 1"). Chat 2 ("Newsletter Hub 2") is a Claude Code chat in this repo:
https://claude.ai/code/session_018Da7i64jkVYnPWHYqbtuEi

Last updated: 7 Dec 2026 (Newsletter Hub 4).

## Where things stand

- **Starting from scratch (owner, 5 Dec 2026).** The next issue is built new. Nothing is scheduled.
- **Issue 01 draft deleted by mistake.** The owner asked to delete all drafts, then changed their mind to keep them.
  The first delete had already gone through: draft `205785147959674662`
  ("Newsletter 01 · Jean-Baptiste Chandelier + everything since August", subject "Jean-Baptiste Chandelier, and
  everything since August", Newsletter group) is gone from MailerLite. Its full HTML is saved at
  `docs/emails/2026-12-newsletter-01-jean-baptiste-chandelier.html`, so it can be rebuilt as a new draft if the owner wants it.
- **Draft clean-up (owner, 5 Dec 2026).** The owner reviewed every draft on a review page
  (https://claude.ai/artifact/Eow6FGRKXYffUiqmJb5WLz) and had 10 deleted: both Kenya drafts, the Tapalpa issue,
  Bir Billing last call, the four "Patreon C2" design options, "Patreon update · 2,000 subscribers" and the empty
  untitled draft. **Two drafts remain, unsent.** Never send, schedule or reuse them without checking with the owner first:

  | ID | Name | Audience |
  |----|------|----------|
  | 200388930129889120 | Patreon update · Website edition | Patrons (empty group) |
  | 195669589924775380 | Untitled campaign - 2026-08-13 ("Kenya from a god's eye view") | none set |

  The Jean-Baptiste Chandelier issue stays deleted unless the owner asks for a rebuild (owner left it undecided).
- **Patrons:** the MailerLite Patrons group is empty, so Patron updates go out as **Patreon posts**, not MailerLite.

## Letter No. 1 (in progress, 5 Dec 2026)

- Owner's brief: the first letter is about a **good first impression** and **educating, not advertising**. It tells
  what happened since August and teaches something real; the "Incredible India" spring tour (Bir Billing, 15 to 24 Apr
  and 25 Apr to 4 May 2027, £1,100, 6 places, 1:3) comes last as a soft invitation with one button.
- Mock-up: https://claude.ai/artifact/A5poLBoC7j3VB3yK9xheU8 (artifact slug `498eae19-cdc4-4719-b5c0-9ea73f104089`,
  live version `1796658119-4bfb` on 7 Dec 2026; republish with the Artifact tool: `url` set to the link, `file_path` index.html, changed files in `files`). Source in `docs/newsletter/mockups/letter-01/`: `index.html` (the review page with A/B and
  desktop/phone switches), `email-b.html` and `email-a.html` (email-safe tables, 600 px, stacks under 620 px).
  Images are local; swap them to hosted URLs when the email is built in MailerLite.
- **Design (owner, 5 Dec 2026): dark, like the website, and short.** Tokens taken from paraglidingatlas.com: bg #141519,
  cards #202127, orange #ff7517, text #f6f4f4 / #b4b4b4, Poppins headings, DM Sans body, square orange button with
  dark text (#171712), uppercase letter-spaced labels, the site's Dates / Length / Launch / From trip strip.
  Short: each section is thumbnails or a photo, a headline, one line, one link.
- **B "Thumbnails" is the current version** (`email-b.html`, 5 Dec 2026). The owner liked the old Cowork JB email's
  "straightforward thumbnails and less text", so B was rebuilt in that style: TAPALPA hero, a two-line origin story
  ("began with one tandem flight: mine, as a child, in the foothills of the Himalaya"), four numbers (10+ years flying,
  500+ guided flights, 86 conversations, 136 countries listening; check on send day), four lessons as thumbnail rows
  linked to the minute, the new JB episode big with his verbatim line "We try to create every seven seconds, 10 seconds
  a new emotion." (≈22:09), "the other eight since August" as a thumbnail list, SRS Piedrahita and Tapalpa and Coupe Icare
  as rows of three thumbnails, "What you'll get here" (3 lines), a 2027 month strip, then INDIA hero, four short
  learning rows (You'll fly / Every day / Your guides / Arrive with), trip strip, one button, forward-to-a-friend box, P.S.
  A "Cards" (`email-a.html`) is the earlier version with older wording, kept only to compare.
- Thumbnails are YouTube's `mqdefault.jpg` (320x180) saved as `img/t-<video id>.jpg`; the JB one is `hqdefault.jpg`
  cropped (`img/jb-big.jpg`; this video has no maxres thumbnail). Lesson 02 and 03 use real frames (`img/l-brett.jpg`,
  `img/l-jb.jpg`) so the same thumbnail doesn't repeat.
- **Newsletter Hub 3 changes (5 Dec 2026, owner's asks):** the wing cut-outs (`build/img/*-cut.png`) had see-through holes
  where the colour mask missed the blue/dark panels; masks now filled (morphological closing + hole fill), TAPALPA and INDIA
  images rebuilt. Polish on B: soft orange radial glow behind each section heading (sits inside the section, no hard edge),
  rounded thumbnails, gradient episode cards with a border, a glowing quote panel, glowing lesson numbers and "136",
  a soft glow under the solid orange buttons, a warm gradient forward box, slightly brighter body text. Gradients and glows
  are extras: clients that drop them (Gmail, Outlook) fall back to the plain dark colours. Live version `1796514729-1abf`.
- **Gliding wings (owner, 7 Dec 2026; replaces the 6 Dec bobbing, which the owner disliked):** heroes are animated GIFs
  (`img/tap-big.gif`, `img/ind-big.gif`, 600 px, 6 fps, 6 s seamless loop, about 1.3 and 1.5 MB). Parallax in three layers:
  the ground drifts back with a slow zoom, the word and caption stay still, wing and pilot creep forward; the run's tail
  dissolves into its start. Plays in Gmail, Apple Mail and phones; Outlook on Windows shows frame one. Sharp 1200 px stills
  stay in `img/*-big.jpg`. If the GIFs must be smaller: lower FPS or raise gifsicle `--lossy` in `build/animate.py`.
  Rebuild: `cd build && node compose.js && python3 animate.py` (needs `apt-get install gifsicle`). Layers: `build/img/*-clean.jpg`
  (wing painted out, OpenCV inpaint), `*-over.png` (shade + word + caption, transparent), `*-cut.png` (wing + pilot, made with
  rembg: BiRefNet for TAPALPA, ISNet for INDIA; redo needs `pip install "rembg[cpu]" opencv-python-headless`).
- **Panel details (owner, 6 Dec 2026):** India details and the trip strip are now rounded cards with 18 px inner padding;
  all cards use `border-spacing:0` so divider lines run edge to edge and episode thumbnails sit flush (rounded left corners).
- Owner still to confirm: B as the final look, the four numbers, the promise "Trip news here first".
- Rebuild the big-word images: `build/compose.html` + `build/compose.js` (Playwright, Poppins from Google Fonts) layer
  `*-base.jpg`, the giant word and the wing cut-out `*-cut.png` (made with a PIL hue mask), then screenshot to `img/*-big.jpg`.
- References: Patagonia (one column, short copy, strong photos) and Atlas Obscura (dark, photo-led) emails; the
  emaillove.com gallery blocks automated reading, so they weren't studied in detail.
- "Since August" facts come from the deleted Cowork issue saved at `docs/emails/2026-12-newsletter-01-jean-baptiste-chandelier.html`.
- Tom de Dorlodot has no transcript yet (vidIQ credits ran out; they refill 20 Dec 2026).
- Open: photo credit for the Himalaya snow photo, subject line, numbers refreshed on send day.

### What the owner asked last (7 Dec 2026, end of Newsletter Hub 3)

- "Looks good, but something feels missing." My answer: **the owner's own voice**. It reads like an index, not a letter.
  Suggested, in order: (1) a short first-person story from the season (80 to 120 words) with one of the owner's own photos,
  right after the numbers; (2) one real quote from a past tour guest or listener (name, country) just before India;
  (3) one full-width photo as a pause between "The other eight" and "From the field". The owner hasn't chosen yet, and the
  story and the quote must come from them: never invent either.
- **Owner: "let's design the other sections section by section, or give me an editable artifact and I'll do the needful there."**
  Recommended: section by section in the chat (one section at a time on the review page, owner approves, next), because the
  email has to stay email-safe HTML, and in-place editing of that HTML in a page is fragile. An editable copy (the artifact
  can save edits made on the page; load the `artifact-capabilities` skill) is the alternative if the owner prefers it.
  Ask which, then start with the top section after the hero.

### Section by section (Newsletter Hub 4, from 7 Dec 2026)

- **Owner chose section by section.** The review page now opens on "Section 1 · Numbers" (`sec-01-numbers.html`:
  the current numbers, then Option 1 Logbook, Option 2 One sentence, Option 3 Story first, my pick) with a
  "Whole letter" button for `email-b.html`. Option 3 has placeholders for the owner's own story, title and photo
  (`img/snowline.jpg` stands in): never write the story for them. Live version `1796658636-98a8`.
- Waiting on: which option, the story and photo if 3, and the numbers. Then move to the next section (Lessons), same
  pattern: `sec-02-<name>.html`, buttons on the review page, owner picks, fold the winner into `email-b.html`.
- **India wing fixed (owner, 7 Dec 2026):** it slid backwards. The India wing faces left, so in `build/animate.py`
  its drift is now `w=(-26,-6)` and the ground `g=(34,4)`. TAPALPA unchanged. gifsicle needed `apt-get update` first.

### Next steps (older, from Newsletter Hub 2)

1. Wait for the owner's verdict on version B (mock-up link above). Make any changes they ask for, check the email at
   600 and 375 px and the review page at 1440 and 390 px with Playwright, republish the artifact, push the sources.
2. Once the owner approves: build it in MailerLite as a **draft only** for the Newsletter group. Host the images
   (MailerLite file manager, or another public URL) and swap the `img/` paths. Never send or schedule it without the
   owner's explicit yes.
3. Owner questions still open: B as the final look; the four numbers; "Trip news here first"; the Himalaya photo
   credit; the subject line ("Four months above the clouds" or "What I learned this season"); and whether the website
   chats still need a heads-up before docs-only pushes to `main` (Website chat 31 said they only need one for website
   files; until the owner answers, keep sending a one-line heads-up).
## Open flags (from the website, not yet fixed)

- The site's episode library stops at **Ep 80 (8 Sep)**.
- The site still advertises **Kenya** bookings, but Kenya isn't running.
- One YouTube title says **"Maxico"** (typo for Mexico).

These are website or YouTube fixes; raise them with the website chats or the owner rather than fixing them from here.

## How the owner works

- **Drafts only.** Never send, schedule or delete anything without the owner's explicit yes.
- **Never send a remaining old draft** (table above) before checking with the owner.
- Written as the owner: first person singular, British spelling, **no em-dashes**.
- Short replies that lead with what changed and what to check.
- The repo is public: no subscriber lists or personal data in it.
- Before any push to `main`, message the active website chat (they share `main`), then push.

## Tools

- MailerLite connector (campaigns, groups, email HTML). `get_campaign` returns the full HTML in `emails[0].content`;
  it is large, so pull it out with `jq`.
- Website chats: titled "Website chat N" (tag `paragliding-atlas-website`); the latest on 5 Dec 2026 is
  "Website chat 31" (https://claude.ai/code/session_018Da7i7nR2nwCjiH7V5o7HD).

## Chat log

| N | Date | What | Link |
|---|------|------|------|
| 1 | to 5 Dec 2026 | Cowork chat: built issue 01 (Jean-Baptiste Chandelier) | Cowork |
| 2 | 5 Dec 2026 | Set-up in this repo; handover, template copy, CLAUDE.md rule; issue 01 draft deleted, restart from scratch; 10 old drafts deleted on owner's choice; Letter 01 mock-ups A and B, B rebuilt with thumbnails and less text | https://claude.ai/code/session_018Da7i64jkVYnPWHYqbtuEi |
| 3 | 5 to 7 Dec 2026 | Letter 01 polish: solid then AI-cut wings, glows and gradient cards, padded India panels, parallax GIF heroes; "what's missing" advice | https://claude.ai/code/session_018Da7i6GvxwBrVGJbZzaPSL |
| 4 | from 7 Dec 2026 | Letter 01: remaining sections one at a time (or an editable copy); story, guest quote, photo pause | https://claude.ai/code/session_018Da7i63nww3YPuMUyJnRzC |
