# Episode overlays (sources)

Approved look, motion, sound and timing rules: `../trailer/STANDARD.md` (section 6b, 13 Dec 2026 updates).

- `static_designs.py`: all 8 overlays as still pages (guest and host name bars, section marker, Patreon, logo,
  subscribe placeholder, newsletter L-bar, end card) over a background frame, for contact sheets.
- `overlay_designs.py`: the animated pages (element-by-element entrances, slide-left exits); Patreon with QR,
  arrows, scan line (3 sweeps, then gone) and a Pro-style phone. Extend the same way to the other overlays.
- `capture.js`: Playwright, pauses all CSS animations and sets `currentTime` per frame, saves transparent PNGs at 30 fps.
- `sfx_mix_example.py`: places sound effects by their peak time (peaks measured with an RMS envelope).

No episode material here: names come from environment variables; assets (logo, QR images, subscribe animation)
come from the overlay board artifact and the Drive "Overlay Kit"; sound effects from the episode's Drive folder.
