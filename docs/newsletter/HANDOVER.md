# Newsletter Hub: handover

Newsletter work for Paragliding Atlas lives in the **Newsletter Hub** chat line, not in the website chats.
Chat 1 was a Cowork chat ("Newsletter Hub 1"). Chat 2 ("Newsletter Hub 2") is a Claude Code chat in this repo:
https://claude.ai/code/session_018Da7i64jkVYnPWHYqbtuEi

Last updated: 5 Dec 2026 (Newsletter Hub 2).

## Where things stand

- **Current issue:** MailerLite draft campaign `205785147959674662`
  ("Newsletter 01 · Jean-Baptiste Chandelier + everything since August").
  - Subject: "Jean-Baptiste Chandelier, and everything since August"
  - From: Aninder, Paragliding Atlas (aninder@paraglidingatlas.com)
  - Audience: the **Newsletter** group (31 subscribers)
  - Email ID inside the campaign: `205785147981694763` (custom HTML, `builder_html`)
  - Status: **draft, not scheduled.** The owner is deciding whether to send it at 17:00 on 6 Dec 2026.
  - Its HTML is the **design template for future issues**. Copy saved at
    `docs/emails/2026-12-newsletter-01-jean-baptiste-chandelier.html` (taken 5 Dec 2026).
    Re-save it if the draft changes before it goes out.
- **Superseded:** the older draft `203910238840031114` ("Newsletter 01 · Tapalpa (draft, chat 22)").
  **Never send it.** Delete it, or any other old draft, only with the owner's yes.
  The website chats were told on 5 Dec 2026 that it is superseded and that newsletters live here now.
- **Patrons:** the MailerLite Patrons group is empty, so Patron updates go out as **Patreon posts**, not MailerLite.

## Open flags (from the website, not yet fixed)

- The site's episode library stops at **Ep 80 (8 Sep)**.
- The site still advertises **Kenya** bookings, but Kenya isn't running.
- One YouTube title says **"Maxico"** (typo for Mexico).

These are website or YouTube fixes; raise them with the website chats or the owner rather than fixing them from here.

## How the owner works

- **Drafts only.** Never send, schedule or delete anything without the owner's explicit yes.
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
| 2 | 5 Dec 2026 | Set-up in this repo; handover, template copy, CLAUDE.md rule | https://claude.ai/code/session_018Da7i64jkVYnPWHYqbtuEi |
