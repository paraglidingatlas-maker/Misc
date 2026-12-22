# Flight display (in-flight UI prototypes) — handover

Live prototypes are claude.ai artifacts (see the owner's brief for the full list).

- Record tab (2 Dec 2026): https://claude.ai/artifact/T6kpGmhxvoCuaBGNGRi4he — source `flight-display/record.html`
  (publish the file as `index.html`). Uses sample record/PB speeds, climb, times and cylinder until the owner sends real ones.
- Glide page, goal horizon: https://claude.ai/artifact/53unaFj17D5Ky3KxsCNasL (source only in the artifact).

- Garud restyle mockup (8 Dec 2026): https://claude.ai/artifact/D9hN9d8TrpvCok3N25B16T — source `flight-display/garud-restyle.html`. Garud screens (Today, In flight, Debrief) in the Glacier look; not yet built into the Garud app.

- Garud look options (9 Dec 2026): https://claude.ai/artifact/JzTg8ZL65Lva8ofe21cvki — source `flight-display/garud-looks.html`. Same Today screen in 7 design languages; recommended Broadcast, then Glacier, then Bento.

- Garud Bento v2 (9 Dec 2026, owner chose Bento): https://claude.ai/artifact/2JzxbXxQcPr4KAU4RtBsM7 — source `flight-display/garud-bento.html`. Moments (morning, launch, landed), live tiles, drag/resize/add edit mode, tap-to-open, light and dark.

Open: owner's real record numbers; rows vs free placement for layouts (recommended: rows); landscape versions.

## Garud app: Bento shipped (21 Dec 2026)

- Bento home screen built into the real Garud Android app (repo paraglidingatlas-maker/Garud, commits 2657aad and 5b984a4 on `main`).
  Installable builds appear under https://github.com/paraglidingatlas-maker/Garud/releases (newest "Test build 0.1.N").
- App icon options: `flight-display/garud-logos.html` (ten variations). Owner first picked Night flight, then settled on **Sky belly with a solid blue tail** (22 Dec; rounds 2 and 3 in `garud-logos-2.html` and `garud-logos-3.html`).
- Live and debrief screens in Garud still have the old dark look; restyling them in Bento is the natural next step.

## Retired for app work (22 Dec 2026)

The owner chose one chat for the Garud app: **Garud Flight Companion 2** (Garud repo, tag `garud`). Work on the app,
its design included, happens there; its notes are `docs/PROJECT_BRIEF.md` in the Garud repo. This chat series
("Paragliding App UI") is closed. Latest Garud build when it closed: 0.1.9 (Bento home, bold font fix, white eagle
icon with a solid blue tail).
