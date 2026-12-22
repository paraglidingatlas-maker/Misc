# Working rules for this repository

## Switch to a new chat before a chat gets long and expensive

Long chats re-send everything said so far on every turn, so cost grows with length. Hand over to a fresh chat as soon as **any** of these is true:

- the conversation has been summarised or compacted once;
- about 30 back-and-forth turns of heavy work (screenshots, builds, publishing) have happened;
- you are about to start a new, separate piece of work in a chat that is already long;
- you notice yourself re-reading files or images you already looked at earlier in the chat.

How to hand over (do all of it, in this order):

1. Finish or cleanly stop the current step. Commit and push everything to `main`, including sources, not only built pages.
2. Update `docs/handover.md`: what was done, live links, where the sources are and how to rebuild, open items, decisions the owner made, and any background work still running.
3. Start the new chat with the `create_session` tool, in the same environment, with this repository as the source and a first message telling it to read `CLAUDE.md` and `docs/handover.md` and then wait for the owner.
   Title it **"Airtribune redesign & updates N"**, where N is one more than this chat's number (owner, 27 Nov 2026).
   This chat's number is in its own title (`get_session`); chats 1–18 run from 23 to 27 Nov 2026, 18 being the one that
   set this rule. Side chats for this project get the next number too.
   Give it the tag `airtribune` (`tags` on `create_session`); all chats 1–18 carry it.
   Add its row to `docs/airtribune-code-chats.md` (index the owner keeps in the claude.ai Airtribune project).
4. Give the owner the new chat's link in one line, then stop doing work in the old chat.
   **Chain limit (13 Dec 2026):** a chat started by another chat can itself start new chats only up to 8 in a row
   (`create_session` then refuses with "lineage depth 8"; no setting changes this). When `get_session` or a refusal shows
   the chain is at depth 7, tell the owner early that the next handover must be started by hand, with the link
   https://claude.ai/code and the exact first message ready to paste. A chat the owner starts by hand resets the chain.

Do not wait to be asked. Say in one line that you are switching and why.

### Other chat series (owner, 30 Nov 2026)

Any chat in this repository that is not an Airtribune chat follows the same handover steps, with these differences:
the new chat keeps the **same title with the next number at the end** ("Paragliding dash cam" → "Paragliding dash cam 2" →
"Paragliding dash cam 3"), and the handover note lives with that project instead of `docs/handover.md`.

- **Atlas Cam** (the "Paragliding dash cam" chats): handover note `atlas-cam/HANDOVER.md`; sources in `atlas-cam/`.
- **Flight display app** (the "Paragliding App UI" chats; owner, 2 Dec 2026): next chats are "Paragliding App UI 2", "3" and so on.
  Handover note `flight-display/HANDOVER.md`; sources in `flight-display/`.
  Closed on 22 Dec 2026: app work, design included, moved to the Garud repo's chat "Garud Flight Companion 2".
- **Episode Overlay Packs** (podcast episode kits, trailers and overlays; chats are titled "Episode Overlay Packs" → "Episode Overlay Packs 2" → …, renamed from "Episode Pack" by the owner on 4 Dec 2026; the next new chat is "Episode Overlay Packs 10"; tag `episode-pack`): hand over as soon as
  the chat gets long. This repo is public, so unreleased episode material (transcripts, quotes, clip lists) never goes in it:
  the handover note is `HANDOVER.md` in the episode's Google Drive folder `Paragliding Atlas Episodes/<slug>/`, read with the
  Google Drive connector. Give the new chat the Drive folder link in its first message.
  **Trailers:** follow `episode-pack/trailer/STANDARD.md` (owner's agreed Diary-of-a-CEO-style recipe, 3 Dec 2026) and
  build them with `episode-pack/trailer/trailer.py`. Paper script approved before any render; no subtitles; music well under voices.
  **Every episode runs the same drill** (STANDARD.md, "The episode drill"): sections → cuts → CapCut prompt → trailer →
  YouTube kit → two Canva thumbnails (YouTube 16:9 + square cover). Work stays in the chat; save to Drive only when needed (handover, oversized files).

## Newsletter Hub (owner, 5 Dec 2026)

Paragliding Atlas newsletters (MailerLite) live in the **Newsletter Hub** chats ("Newsletter Hub 2", "Newsletter Hub 3", …),
not in the website chats. Handover note: `docs/newsletter/HANDOVER.md`; email HTML copies: `docs/emails/`.

- Drafts only: never send, schedule or delete a campaign, draft or subscriber without the owner's explicit yes.
- The old MailerLite drafts stay in the account, unsent (owner, 5 Dec 2026). Never send or schedule any of them, or reuse one,
  without checking with the owner first. New issues start from scratch.
- Write as the owner: first person singular, British spelling, no em-dashes. Short replies that lead with what changed and what to check.
- Before any push to `main`, message the active website chat (they share `main`), then push.
- When the chat gets long (same triggers as above), do this without waiting to be asked:
  1. Update `docs/newsletter/HANDOVER.md` and push everything to `main`.
  2. Start the next chat with `create_session` (same environment, this repo as source), titled **"Newsletter Hub N"**,
     one more than this chat's number (`get_session` shows it), tag `newsletter`. First message: read `CLAUDE.md` and
     `docs/newsletter/HANDOVER.md`, then wait for the owner. Add its row to the chat log in the handover note.
  3. Give the owner its link in one line and stop working in the old chat.

## Project conventions (Airtribune redesign concept)

- The owner is **officially hired by Airtribune** for this project (owner, 25 Nov 2026): no "concept / not affiliated" banner or footer wording. Keep factual notes where data is illustrative (feed, thumbnail study).
- Photos are by Aninder Singh / Paragliding Atlas (SRS Tapalpa 2026): always credit them. SRS logo © Sports-Class Racing Series.
- Event place photos (`events/img/places/<airtribune-slug>.jpg`) are the organisers' own uploads on each Airtribune event page; the owner approved using them (25 Nov 2026). Picks and sources: `events/img/places/SOURCES.json`.
- Buttons are **solid orange** (`#FF5F00`, white text). Do not make them translucent or glassy; the owner rejected that. Cards may be frosted glass.
- Layout references the owner likes: SailGP (sailgp.com) event and calendar pages; typographic, broadcast-style information instead of boxed cards with icons.
- Check every page at 1440 px and 390 px wide with Playwright before pushing; no console errors, no horizontal scroll.
- Public site: https://paraglidingatlas-maker.github.io/Misc/airtribune-redesign/ (GitHub Pages from `main`; note the capital M in `Misc`).
