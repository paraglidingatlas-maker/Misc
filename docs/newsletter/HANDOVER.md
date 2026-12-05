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
- **Old drafts stay, unsent.** Never send, schedule or reuse any of them without checking with the owner first:

  | ID | Name | Audience |
  |----|------|----------|
  | 204637964903384074 | Kenya · Book a call before December | Newsletter |
  | 203910238840031114 | Newsletter 01 · Tapalpa (draft, chat 22) | all active subscribers |
  | 201100942820509297 | Kenya 2027 launch · Kerio Valley | Newsletter |
  | 200388930129889120 | Patreon update · Website edition | Patrons |
  | 199876925082044097 | Patreon C2 · Daylight | Patrons |
  | 199876750107214935 | Patreon C2 · Ember | Patrons |
  | 199876584195229036 | Patreon C2 · Royal HUD | Patrons |
  | 199876223832163368 | Patreon C2 · Night nav | Patrons |
  | 199795407480424404 | India last call · Bir Billing 21 Oct and 3 Nov 2026 | Newsletter |
  | 199529673210725683 | Patreon update · 2,000 subscribers | Patrons |
  | 195684993204225157 | Untitled campaign - 2026-08-13 (empty) | none |
  | 195669589924775380 | Untitled campaign - 2026-08-13 ("Kenya from a god's eye view") | none |

  Several are out of date (Kenya isn't running; the Bir Billing dates have passed). The Tapalpa one goes to **all** subscribers.
- **Patrons:** the MailerLite Patrons group is empty, so Patron updates go out as **Patreon posts**, not MailerLite.

## Open flags (from the website, not yet fixed)

- The site's episode library stops at **Ep 80 (8 Sep)**.
- The site still advertises **Kenya** bookings, but Kenya isn't running.
- One YouTube title says **"Maxico"** (typo for Mexico).

These are website or YouTube fixes; raise them with the website chats or the owner rather than fixing them from here.

## How the owner works

- **Drafts only.** Never send, schedule or delete anything without the owner's explicit yes.
- **Never send an old draft** (table above) before checking with the owner.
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
| 2 | 5 Dec 2026 | Set-up in this repo; handover, template copy, CLAUDE.md rule; issue 01 draft deleted, restart from scratch | https://claude.ai/code/session_018Da7i64jkVYnPWHYqbtuEi |
