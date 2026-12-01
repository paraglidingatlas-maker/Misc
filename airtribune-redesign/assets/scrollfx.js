/* Scroll feel for the content pages (event pages, calendar, landing, replays index), adapted from the Get2Gether site:
   - Lenis smooth wheel scrolling (assets/lenis.min.js; load it before this file). Touch keeps native scrolling.
   - Reveals as things come into view, chosen per page with CSS selectors on this script tag:
       data-rv      fade and rise              data-img   photo opens out of a clip with a slight zoom-out
       data-line    headline slides up from a mask        data-stagger  children of these reveal one after another
   - data-depth="0.12" on an element: it drifts slower than the page (parallax), using the CSS translate property so it
     never fights an element's own transform or animation. Give it room (taller than its frame).
   - data-pin on a section with a [data-pin-track] row inside: on wide screens with a mouse or trackpad the section holds
     still while scrolling moves the row sideways (the Get2Gether gallery). data-pin-top="64" keeps it under a sticky bar.
   - data-prevent: selector for elements that keep the wheel to themselves (maps that zoom).
   With prefers-reduced-motion nothing moves: Lenis is off, everything is shown, no parallax, no pinning. */
(function(){
  const S = document.currentScript, D = document, R = D.documentElement;
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches, fine = matchMedia("(pointer: fine)").matches;
  const $$ = (s, r) => { if (!s) return []; try { return Array.from((r || D).querySelectorAll(s)); } catch (e) { return []; } };
  const cfg = k => S && S.getAttribute("data-" + k);

  const css = D.createElement("style");
  css.textContent = `:root{--sfx-ease:cubic-bezier(.16,1,.3,1)}
html.lenis,html.lenis body{height:auto}
.lenis.lenis-smooth{scroll-behavior:auto!important}
.lenis.lenis-smooth [data-lenis-prevent]{overscroll-behavior:contain}
.sfx .rv{transition:opacity 1.1s var(--sfx-ease) var(--d,0s),transform 1.1s var(--sfx-ease) var(--d,0s)}
.sfx .rv:not(.in){opacity:0;transform:translateY(28px)}
.sfx .rv-line{transition:clip-path 1.1s var(--sfx-ease) var(--d,0s),transform 1.1s var(--sfx-ease) var(--d,0s)}
.sfx .rv-line:not(.in){clip-path:inset(0 0 100% 0);transform:translateY(.4em)}
.sfx .rv-img{transition:clip-path 1.3s var(--sfx-ease) var(--d,0s)}
.sfx .rv-img:not(.in){clip-path:inset(9% 0 0 0)}
.sfx .rv-img img{transition:transform 1.8s var(--sfx-ease) var(--d,0s)}
.sfx .rv-img:not(.in) img{transform:scale(1.12)}
.pin-on .pin-in{position:sticky;top:var(--pin-top,0px);min-height:calc(100vh - var(--pin-top,0px));display:flex;flex-direction:column;justify-content:center;overflow:hidden}
.pin-on [data-pin-track]{overflow:visible!important;scroll-snap-type:none!important;will-change:transform;cursor:auto!important}`;
  D.head.appendChild(css);

  /* ---------- smooth scroll ---------- */
  $$(cfg("prevent")).forEach(el => el.setAttribute("data-lenis-prevent", ""));
  let lenis = null;
  if (!reduce && window.Lenis) {
    try {
      const top = parseFloat(cfg("offset") || "0");
      lenis = new Lenis({ lerp: .09, smoothWheel: true, allowNestedScroll: true, anchors: { offset: -top } });
      (function raf(t){ lenis.raf(t); requestAnimationFrame(raf); })(performance.now());
    } catch (e) { lenis = null; }
  }
  window.SFX = { lenis };

  /* ---------- reveals ---------- */
  if (!reduce && "IntersectionObserver" in window) R.classList.add("sfx");
  const tag = (sel, cls) => $$(sel).forEach(el => el.classList.add(cls));
  tag(cfg("rv"), "rv"); tag(cfg("img"), "rv-img"); tag(cfg("line"), "rv-line");
  $$(cfg("stagger")).forEach(p => Array.from(p.children).forEach((c, i) => { c.classList.add("rv"); c.style.setProperty("--d", (Math.min(i, 8) * .09).toFixed(2) + "s"); }));
  const all = $$(".rv,.rv-img,.rv-line");
  if (R.classList.contains("sfx")) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }),
      { rootMargin: "0px 0px -8% 0px", threshold: .06 });
    all.filter(el => !el.classList.contains("rv-line")).forEach(el => io.observe(el));
    // a masked headline has no visible area, so watch its parent
    const io2 = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { Array.from(e.target.children).forEach(h => h.classList.contains("rv-line") && h.classList.add("in")); io2.unobserve(e.target); } }),
      { rootMargin: "0px 0px -8% 0px" });
    $$(".rv-line").forEach(h => io2.observe(h.parentElement));
    // a jump (End key, anchor, find in page) can skip past things without them ever intersecting: show what is above the view
    let left = all.slice(), qt = 0;
    // and at the very bottom of the page, whatever sits in the last few pixels shows too
    const sweep = () => { qt = 0; const end = scrollY + innerHeight >= R.scrollHeight - 4;
      left = left.filter(el => { if (el.classList.contains("in")) return false;
        if (end || (el.classList.contains("rv-line") ? el.parentElement : el).getBoundingClientRect().top < innerHeight * .97) { el.classList.add("in"); return false; } return true; }); };
    addEventListener("scroll", () => { if (!qt && left.length) qt = setTimeout(sweep, 120); }, { passive: true });
    setTimeout(sweep, 400);   // a page shorter than the window never scrolls
  } else all.forEach(el => el.classList.add("in"));

  /* ---------- parallax ---------- */
  const deep = reduce ? [] : $$("[data-depth]");
  /* ---------- pinned sideways rows ---------- */
  const pins = $$("[data-pin]").map(sec => ({ sec, inner: sec.querySelector("[data-pin-in]") || sec.firstElementChild, track: sec.querySelector("[data-pin-track]"), on: false, travel: 0 }))
    .filter(p => p.inner && p.track);
  function pinMode(){
    pins.forEach(p => {
      const want = !reduce && fine && innerWidth >= 900 && innerHeight >= 600;
      p.sec.classList.toggle("pin-on", want); p.inner.classList.toggle("pin-in", want); p.track.style.transform = "";
      p.sec.style.setProperty("--pin-top", (p.sec.dataset.pinTop || 0) + "px");
      p.travel = want ? Math.max(0, p.track.scrollWidth - p.track.clientWidth) : 0;
      if (want && p.travel < 160) { p.sec.classList.remove("pin-on"); p.inner.classList.remove("pin-in"); p.travel = 0; }
      p.on = p.travel > 0;
      p.sec.style.height = p.on ? (p.inner.offsetHeight + p.travel) + "px" : "";
    });
  }
  function tick(){
    const vh = innerHeight;
    deep.forEach(el => { const r = (el.parentElement || el).getBoundingClientRect();
      if (r.bottom < -200 || r.top > vh + 200) return;
      el.style.translate = `0 ${((r.top + r.height / 2 - vh / 2) * -parseFloat(el.dataset.depth || .1)).toFixed(1)}px`; });
    pins.forEach(p => { if (!p.on) return; const r = p.sec.getBoundingClientRect(), top = parseFloat(p.sec.dataset.pinTop || 0);
      const k = Math.max(0, Math.min(1, (top - r.top) / Math.max(1, r.height - p.inner.offsetHeight)));
      p.track.style.transform = `translate3d(${(-k * p.travel).toFixed(1)}px,0,0)`; });
  }
  if (deep.length || pins.length) {
    pinMode(); addEventListener("load", pinMode);
    let rt; addEventListener("resize", () => { clearTimeout(rt); rt = setTimeout(() => { pinMode(); tick(); }, 150); });
    if (lenis) lenis.on("scroll", tick); else addEventListener("scroll", tick, { passive: true });
    tick();
  }
})();
