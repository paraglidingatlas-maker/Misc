# Newsletter Hub: handover

Newsletter work for Paragliding Atlas lives in the **Newsletter Hub** chat line, not in the website chats.
Chat 1 was a Cowork chat ("Newsletter Hub 1"). Chat 2 ("Newsletter Hub 2") is a Claude Code chat in this repo:
https://claude.ai/code/session_018Da7i64jkVYnPWHYqbtuEi

Last updated: 5 Dec 2026 (Newsletter Hub 2).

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
- Mock-up: https://claude.ai/artifact/A5poLBoC7j3VB3yK9xheU8 ; source in `docs/newsletter/mockups/letter-01/`
  (`email.html` is email-safe tables; images are local, swap to hosted URLs when built in MailerLite).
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
- Owner still to confirm: B as the final look, the four numbers, the promise "Trip news here first".
- Rebuild the big-word images: `build/compose.html` + `build/compose.js` (Playwright, Poppins from Google Fonts) layer
  `*-base.jpg`, the giant word and the wing cut-out `*-cut.png` (made with a PIL hue mask), then screenshot to `img/*-big.jpg`.
- References: Patagonia (one column, short copy, strong photos) and Atlas Obscura (dark, photo-led) emails; the
  emaillove.com gallery blocks automated reading, so they weren't studied in detail.
- "Since August" facts come from the deleted Cowork issue saved at `docs/emails/2026-12-newsletter-01-jean-baptiste-chandelier.html`.
- Tom de Dorlodot has no transcript yet (vidIQ credits ran out; they refill 20 Dec 2026).
- Open: photo credit for the Himalaya snow photo, subject line, numbers refreshed on send day.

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
| 2 | 5 Dec 2026 | Set-up in this repo; handover, template copy, CLAUDE.md rule; issue 01 draft deleted, restart from scratch; 10 old drafts deleted on owner's choice | https://claude.ai/code/session_018Da7i64jkVYnPWHYqbtuEi |
