/* v4-calendar.js: the SRS 2027 race calendar (chat 29, 23 Nov 2026; tools/v4_srs_calendar.py).
   1. A page rises a little as it scrolls into view (class is-in; off under reduced motion, and nothing is hidden
      without this script).
   2. The viewer: a page opened large in a <dialog>. It first fits the screen; a click shows it at full size, to be
      moved by scrolling; on a touch screen two fingers pinch it larger or smaller and a double tap zooms in on the
      point tapped and back out (audit 22 Dec 2026, 6.9: a tap jumped straight to full size, and pinching zoomed the
      whole page under the viewer). Arrows and swipes for the page before and the next, Escape or the cross to close,
      Download and Share in the bar. Without this script each page is a plain link to its large image.
   3. The line of months, where it slides sideways, fades out at the end that has more months to come (6.8). */
(function (w, d) {
  "use strict";
  var root = d.querySelector(".cal");
  if (!root) return;
  var calm = w.matchMedia && w.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // 1. the rise
  var sheets = [].slice.call(root.querySelectorAll(".cal-sheet"));
  if (!calm && "IntersectionObserver" in w) {
    root.classList.add("cal-js");
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -12% 0px", threshold: .12 });
    sheets.forEach(function (s) { io.observe(s); });
  }

  // 3. the line of months: which of its ends has more months beyond it (here, before the viewer, which stops the
  // script where a browser has no <dialog>)
  var rail = root.querySelector(".cal-rail");
  if (rail) {
    var ends = function () {
      var max = rail.scrollWidth - rail.clientWidth, x = rail.scrollLeft;
      rail.classList.toggle("is-all", max <= 1);
      rail.classList.toggle("is-end", max > 1 && x >= max - 1);
      rail.classList.toggle("is-mid", max > 1 && x > 1 && x < max - 1);
    };
    rail.addEventListener("scroll", ends, { passive: true });
    addEventListener("resize", ends);
    ends();
  }

  // 2. the viewer
  var lb = d.getElementById("cal-lb");
  if (!lb || !lb.showModal) return;
  var img = lb.querySelector("img"), box = lb.querySelector(".cal-lb-s"), cap = lb.querySelector(".cal-lb-c"),
      dl = lb.querySelector(".cal-lb-dl"), sh = lb.querySelector(".cal-lb-sh"),
      prev = lb.querySelector(".cal-lb-p"), next = lb.querySelector(".cal-lb-nx");
  var items = sheets.map(function (s) {
    var a = s.querySelector(".cal-page"), i = a.querySelector("img"), h = s.querySelector("h2"), n = s.querySelector(".cal-no"),
        l = s.querySelector(".cal-dl"), b = s.querySelector("[data-share]");
    return { id: s.id, big: a.getAttribute("href"), small: i.currentSrc || i.src, alt: i.alt, name: h ? h.textContent : "",
             no: n ? n.textContent : "", file: l ? l.getAttribute("download") : "", title: b ? b.getAttribute("data-share-title") : "", a: a };
  });
  // the pages start at January: the cover is the opening's own picture, and the viewer's first page (6.8). A page
  // built before that still carries the cover as a sheet, and keeps it
  var co = root.querySelector(".cal-open-sheet[data-cal]");
  if (co && !items.some(function (it) { return it.a.getAttribute("data-cal") === co.getAttribute("data-cal"); })) {
    var ci = co.querySelector("img"), cn = co.getAttribute("data-name") || "Cover";
    items.unshift({ id: co.id || "cover", big: co.getAttribute("href"), small: ci.currentSrc || ci.src, alt: ci.alt, name: cn, no: cn,
                    file: co.getAttribute("data-dl") || "", title: cn, a: co });
  }
  var at = -1, from = null;

  function show(k) {
    at = Math.max(0, Math.min(items.length - 1, k));
    var it = items[at];
    setZoom(1);
    img.src = it.small;                      // the small copy at once, the large one over it when it has loaded
    img.alt = it.alt;
    var big = new Image();
    big.onload = function () { if (items[at] === it) img.src = it.big; };
    big.src = it.big;
    cap.textContent = "";
    [it.no === it.name ? "" : it.no, it.name].forEach(function (t) {
      if (!t) return;
      if (cap.firstChild) cap.appendChild(d.createTextNode(" "));
      var sp = d.createElement("span"); sp.textContent = t; cap.appendChild(sp);
    });
    dl.href = it.big; dl.setAttribute("download", it.file);
    sh.setAttribute("data-share-url", "#" + it.id); sh.setAttribute("data-share-title", it.title);
    prev.disabled = at === 0; next.disabled = at === items.length - 1;
  }
  function open(k, el) {
    from = el || null;
    show(k);
    if (!lb.open) lb.showModal();
  }
  /* the zoom: z = 1 is the page fitted to the screen; above it the page is drawn z times that size and the box scrolls
     over it. Every change keeps the point under the pointer or between the fingers where it was. As far as the large
     file's own pixels (2400 wide), and never less than twice the fitted size */
  var z = 1, NAT = 2400, ASP = 2400 / 1696;
  function fitted() {
    var bw = box.clientWidth, bh = box.clientHeight;
    return bw / bh > ASP ? { w: bh * ASP, h: bh } : { w: bw, h: bw / ASP };
  }
  function zMax() { return Math.max(2, NAT / fitted().w); }
  function setZoom(nz, cx, cy) {
    var r = img.getBoundingClientRect(), br = box.getBoundingClientRect();
    if (cx === undefined) { cx = br.left + br.width / 2; cy = br.top + br.height / 2; }
    var fx = r.width ? (cx - r.left) / r.width : .5, fy = r.height ? (cy - r.top) / r.height : .5;
    z = Math.max(1, Math.min(zMax(), nz));
    if (z < 1.02) {
      z = 1; lb.classList.remove("is-zoom"); img.style.width = img.style.height = ""; return;
    }
    var f = fitted();
    lb.classList.add("is-zoom"); img.style.width = f.w * z + "px"; img.style.height = f.h * z + "px";
    box.scrollLeft = fx * f.w * z - (cx - br.left);
    box.scrollTop = fy * f.h * z - (cy - br.top);
  }
  // a click: the fitted page or the file's full size, at the point clicked
  function zoom(e) { setZoom(z > 1 ? 1 : zMax(), e && e.clientX, e && e.clientY); }

  d.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("[data-cal]");
    if (!a || e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    var k = -1, id = +a.getAttribute("data-cal");
    items.forEach(function (it, i) { if (+it.a.getAttribute("data-cal") === id) k = i; });
    if (k < 0) return;
    e.preventDefault();
    open(k, a);
  });
  // a mouse clicks; a finger double-taps (below), so a single tap does nothing and a scroll never zooms
  var touchAt = 0;
  img.addEventListener("click", function (e) { if (Date.now() - touchAt > 700) zoom(e); });
  box.addEventListener("click", function (e) { if (e.target === box) lb.close(); });
  lb.querySelector(".cal-lb-x").addEventListener("click", function () { lb.close(); });
  prev.addEventListener("click", function () { show(at - 1); });
  next.addEventListener("click", function () { show(at + 1); });
  lb.addEventListener("keydown", function (e) {
    if (e.key === "ArrowLeft") { show(at - 1); e.preventDefault(); }
    else if (e.key === "ArrowRight") { show(at + 1); e.preventDefault(); }
  });
  lb.addEventListener("close", function () { img.removeAttribute("src"); if (from && from.focus) from.focus({ preventScroll: true }); });

  /* a finger: a swipe to the side on the fitted page is the page before or the next; two fingers pinch the page larger
     or smaller about the point between them; a double tap zooms in on the point tapped (about three times), or back
     to the fitted page. The box lets the browser pan with one finger (touch-action, v4-calendar.css) but keeps pinch
     and double tap for itself, so the page under the viewer never zooms */
  var x0 = null, y0 = 0, t0 = 0, pinch = null, lastTap = { t: 0, x: 0, y: 0 };
  function gap(t) { return Math.hypot(t[0].clientX - t[1].clientX, t[0].clientY - t[1].clientY); }
  box.addEventListener("touchstart", function (e) {
    touchAt = Date.now();
    if (e.touches.length === 2) { x0 = null; pinch = { d: gap(e.touches), z: z }; return; }
    pinch = null;
    x0 = e.touches.length === 1 && z === 1 ? e.touches[0].clientX : null; y0 = e.touches[0].clientY; t0 = Date.now();
  }, { passive: true });
  box.addEventListener("touchmove", function (e) {
    if (!pinch || e.touches.length !== 2) return;
    e.preventDefault();
    var t = e.touches;
    setZoom(pinch.z * gap(t) / pinch.d, (t[0].clientX + t[1].clientX) / 2, (t[0].clientY + t[1].clientY) / 2);
  }, { passive: false });
  box.addEventListener("touchend", function (e) {
    touchAt = Date.now();
    if (pinch) { if (e.touches.length < 2) pinch = null; return; }
    var c = e.changedTouches[0], dx = x0 === null ? 0 : c.clientX - x0, dy = c.clientY - y0;
    if (x0 !== null && Math.abs(dx) > 60 && Math.abs(dx) > 2 * Math.abs(dy)) { x0 = null; show(at + (dx < 0 ? 1 : -1)); return; }
    x0 = null;
    // a tap (short, still): a second one soon after and close by is a double tap
    if (Date.now() - t0 < 300 && Math.abs(c.clientY - y0) < 12) {
      var n = Date.now();
      if (n - lastTap.t < 320 && Math.hypot(c.clientX - lastTap.x, c.clientY - lastTap.y) < 30 && e.target === img) {
        setZoom(z > 1 ? 1 : Math.min(zMax(), 3), c.clientX, c.clientY); lastTap.t = 0;
        if (e.cancelable) e.preventDefault();
      } else lastTap = { t: n, x: c.clientX, y: c.clientY };
    }
  }, { passive: false });
  addEventListener("resize", function () { if (lb.open && z > 1) setZoom(z); });

})(window, document);
