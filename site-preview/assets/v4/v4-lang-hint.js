/* The visitor's own language (chat 37, owner 24 Dec 2026). On an English page that has a translation, a visitor
   whose browser asks for German, French, Spanish or Chinese is offered that page in their language: a small card
   under the language menu, never an automatic switch on a first visit (Google's advice; nobody is trapped).
   The choice is kept in this browser (localStorage "pa-lang", no cookie, nothing sent anywhere): a visitor who
   chose a language is taken to it on their next English page that has one; choosing English (in the card or the
   menu) stops both the card and the switch. */
(function () {
  var D = document, KEY = "pa-lang", LANGS = ["de", "fr", "es", "zh"];
  var T = {   // [the link, "stay in English" for the close button]
    de: ["Diese Seite auf Deutsch lesen", "Weiter auf Englisch"],
    fr: ["Lire cette page en français", "Rester en anglais"],
    es: ["Leer esta página en español", "Seguir en inglés"],
    zh: ["阅读本页中文版", "继续浏览英文版"]
  };
  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function set(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  function code(h) { h = (h || "").toLowerCase(); return h.indexOf("zh") === 0 ? "zh" : h.slice(0, 2); }

  // a choice made in the language menu (or the translated page's "read the English page" link) is remembered
  D.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest(".v4-lang a[hreflang], .v4-i18n-note a[hreflang]");
    if (a) set(code(a.getAttribute("hreflang")));
  }, true);

  if (code(D.documentElement.lang) !== "en") return;
  var alt = {};
  [].forEach.call(D.querySelectorAll('.v4-lang a[hreflang]'), function (a) { alt[code(a.getAttribute("hreflang"))] = a.href; });

  var saved = get();
  if (saved) {
    // returning visitor who chose a language: go there, keeping the place on the page (#photo-name, ?query)
    if (saved !== "en" && alt[saved] && !/[?&]lang=en\b/.test(location.search)) location.replace(alt[saved] + location.search + location.hash);
    return;
  }
  var want = null, prefs = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language];
  for (var i = 0; i < prefs.length; i++) {
    var c = code(prefs[i]);
    if (c === "en") return;                 // English comes first for this visitor: no card
    if (LANGS.indexOf(c) > -1) { want = c; break; }
  }
  if (!want || !alt[want]) return;

  var t = T[want], hl = want === "zh" ? "zh-Hans" : want;
  var card = D.createElement("aside");
  card.className = "v4-lhint";
  card.setAttribute("lang", hl);
  card.innerHTML =
    '<a class="v4-lhint-go"><svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true" fill="none" stroke="currentColor" ' +
    'stroke-width="1.5"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3z"/></svg>' +
    '<span></span><i aria-hidden="true">&rarr;</i></a><button type="button" class="v4-lhint-x"><svg viewBox="0 0 24 24" width="12" height="12" ' +
    'aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M6 6l12 12M18 6L6 18"/></svg></button>';
  var go = card.querySelector(".v4-lhint-go");
  go.querySelector("span").textContent = t[0];
  go.href = alt[want] + location.search + location.hash;
  go.hreflang = hl;
  go.addEventListener("click", function () { set(want); });
  var x = card.querySelector(".v4-lhint-x");
  x.setAttribute("aria-label", t[1]);
  x.title = t[1];
  function stay() { set("en"); card.classList.remove("is-in"); setTimeout(function () { card.remove(); }, 500); }
  x.addEventListener("click", stay);
  D.addEventListener("keydown", function (e) { if (e.key === "Escape" && card.isConnected) stay(); });

  // owner, 24 Dec: top right, its right edge on the right edge of the nav's last item (Enquire Now on a laptop,
  // the menu button on a phone), just under the nav; it goes away while the visitor scrolls down and comes back
  // when they scroll up (under the pinned nav, if that slides in)
  function navOf() {
    var pinned = D.querySelector("nav.v2-nav-pinned");
    if (pinned && pinned.getBoundingClientRect().bottom > 0) return pinned;
    var g = D.querySelector(".v4-lang summary");
    return g ? g.closest("nav") : D.querySelector(".page-wrap>nav");
  }
  function place() {
    if (!card.isConnected) return;
    var nav = navOf(), vw = D.documentElement.clientWidth, right = vw - 12, top = 10;
    if (nav) {
      var nr = nav.getBoundingClientRect(), edge = 0;
      [].forEach.call(nav.children, function (el) {
        var r = el.getBoundingClientRect();
        if (r.width && r.height && getComputedStyle(el).visibility !== "hidden" && r.right <= vw) edge = Math.max(edge, r.right);
      });
      if (edge) right = edge;
      top = Math.max(nr.bottom, 0) + 10;
    }
    card.style.right = Math.max(0, vw - right) + "px";
    card.style.top = top + "px";
  }
  window.addEventListener("resize", place);
  var lastY = window.scrollY, ticking = false, gone = false;
  window.addEventListener("scroll", function () {
    if (ticking || !card.isConnected) return;
    ticking = true;
    requestAnimationFrame(function () {
      var y = window.scrollY, dy = y - lastY;
      if (dy > 4 && y > 24 && !gone) { gone = true; card.classList.remove("is-in"); }
      else if (dy < -4 && gone) { gone = false; place(); card.classList.add("is-in"); setTimeout(place, 380); }
      if (Math.abs(dy) > 4) lastY = y;
      ticking = false;
    });
  }, { passive: true });
  function show() {
    D.body.appendChild(card);
    place();
    if (window.scrollY > 24) { gone = true; return; }   // already down the page: wait for a scroll up
    requestAnimationFrame(function () { requestAnimationFrame(function () { card.classList.add("is-in"); }); });
  }
  // let the page's own opening play first
  if (D.readyState === "complete") setTimeout(show, 1200);
  else window.addEventListener("load", function () { setTimeout(show, 1200); });
})();
