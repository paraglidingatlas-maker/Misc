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
  and 25 Apr to 4 May 2027, £1,100, 6 places, 1:3) comes last as a soft invitation, no big button.
- Mock-up: https://claude.ai/artifact/A5poLBoC7j3VB3yK9xheU8 ; source in `docs/newsletter/mockups/letter-01/`
  (`email.html` is email-safe tables; images are local, swap to hosted URLs when built in MailerLite).
- **Design (owner, 5 Dec 2026): dark, like the website, and short.** Tokens taken from paraglidingatlas.com: bg #141519,
  cards #202127, orange #ff7517, text #f6f4f4 / #b4b4b4, Poppins headings, DM Sans body, square orange button with
  dark text (#171712), uppercase letter-spaced labels, the site's Dates / Length / Launch / From trip strip.
  About 400 words: each section is a photo or card, a headline, one or two lines, one link.
- Sections: intro with portrait, 4 numbers, four lesson cards (Brett Janaway x2, JB Chandelier, Luc Armant, each linked
  to the minute), new JB episode, SRS + Coupe Icare cards, library line, India with trip strip and button, P.S.
- **Two designs on the mock-up page** (switch at the top): A "Cards" (`email-a.html`) and B "Big words"
  (`email-b.html`): giant TAPALPA / INDIA behind the photo with the wing cut out in front, like the homepage's KENYA hero;
  centred; lessons as a numbered list; a 2027 month strip (Apr and May lit orange). Owner to pick A, B or a mix.
  B uses real video frames (i.ytimg.com `maxres1-3.jpg`), not YouTube thumbnails: Brett at the whiteboard above the
  lessons, JB portrait with his verbatim line "We try to create every seven seconds, 10 seconds a new emotion." (≈22:09),
  the Vapor interview at Coupe Icare.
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
