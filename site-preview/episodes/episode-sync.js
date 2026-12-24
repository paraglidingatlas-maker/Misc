/* The episode page follows the conversation.
 *
 * Any timestamp in the transcript (and each chapter's own time, and each
 * stretch of the chapter timeline) jumps the video to that moment and plays it. While the video plays, the line being spoken is
 * lit and the chapter rail follows the playback instead of the scroll.
 *
 * It talks to the YouTube embed through the same postMessage protocol the
 * YouTube iframe API uses, so no YouTube script is loaded into this page: the
 * embed carries enablejsapi=1 (generate_chapter_deck.py), this file says
 * "listening", and the player answers with its time.
 *
 * A v4 page shows the film's own still and a play button (a.cd-yt, written by
 * tools/v4_pass.py) until the visitor asks for the video (audit 22 Dec 2026,
 * 7.3): the embed, and the megabyte YouTube sends with it, load only then. The
 * button, or a timestamp pressed first, puts the embed in its place, playing
 * from that second. The button is the film's YouTube link, so with no script
 * it plays there.
 *
 * If the player never answers (blocked, offline, a browser that refuses), the
 * page is exactly what it was, and a timestamp still works: it reloads the
 * embed at that second instead. Nothing here is needed to read the page.
 */
(function () {
  "use strict";
  var frame = document.querySelector(".cd-player iframe");
  var face = !frame && document.querySelector(".cd-player a.cd-yt[data-embed]");
  var lines = [].slice.call(document.querySelectorAll(".cd-line"));
  if (!frame && !face) return;
  var player = (frame || face).parentNode;

  function secs(t) {
    var p = (t || "").trim().split(":").map(Number);
    if (p.some(isNaN)) return null;
    return p.reduce(function (a, b) { return a * 60 + b; }, 0);
  }

  // Every line's start time, in order.
  var times = lines.map(function (l) {
    var ts = l.querySelector(".cd-ts");
    return ts ? secs(ts.textContent) : null;
  });
  var chaps = [].slice.call(document.querySelectorAll(".cd-chap"));
  var chapTimes = chaps.map(function (a) {
    var t = a.querySelector("time");
    return t ? secs(t.textContent) : null;
  });

  var live = false;          // the player has answered at least once
  var playing = false;
  var now = -1;              // index of the lit line
  var origin = "*";
  var pending = null;        // where to play from once a player loaded on request answers

  function send(func, args) {
    if (!frame) return;
    try {
      frame.contentWindow.postMessage(JSON.stringify(
        { event: "command", func: func, args: args || [], id: 1, channel: "widget" }), origin);
    } catch (e) {}
  }

  // Say "listening" until the player answers; that is what makes it start
  // sending its time. Retries for a while, because the embed loads lazily.
  var tries = 0;
  function hello() {
    if (!frame || live || tries++ > 60) return;
    try {
      frame.contentWindow.postMessage(JSON.stringify(
        { event: "listening", id: 1, channel: "widget" }), "*");
    } catch (e) {}
    setTimeout(hello, 500);
  }
  function watch() {
    frame.addEventListener("load", function () { tries = 0; hello(); });
    hello();
  }
  if (frame) watch();

  // The embed in place of the still, playing from t (seconds).
  function load(t) {
    if (frame) return;
    var at = Math.max(0, Math.floor(t || 0));
    frame = document.createElement("iframe");
    frame.src = face.getAttribute("data-embed") + "&autoplay=1" + (at ? "&start=" + at : "");
    frame.title = face.getAttribute("data-title") || "";
    frame.setAttribute("allow", "accelerometer; autoplay; clipboard-write; encrypted-media; picture-in-picture");
    frame.setAttribute("referrerpolicy", "strict-origin-when-cross-origin");
    frame.setAttribute("allowfullscreen", "");
    pending = at;
    face.parentNode.replaceChild(frame, face);
    player.classList.add("is-on");
    watch();
    try { frame.focus(); } catch (e) {}
    try { document.dispatchEvent(new CustomEvent("cdvideo", { detail: frame })); } catch (e) {}
  }
  if (face) {
    face.addEventListener("click", function (e) {
      // a new tab or window asked for (a middle click, a modifier) goes to YouTube as the link says
      if (e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      e.preventDefault();
      load(0);
    });
  }
  // The phone bar's Play (src/v2-immersive.js): the video loads and plays.
  window.cdPlay = function () { if (!frame) load(0); else send("playVideo"); };

  window.addEventListener("message", function (e) {
    if (!frame || e.source !== frame.contentWindow) return;
    var m;
    try { m = typeof e.data === "string" ? JSON.parse(e.data) : e.data; } catch (err) { return; }
    if (!m || !m.event) return;
    var first = !live;
    live = true;
    if (/^https:\/\/www\.youtube(-nocookie)?\.com$/.test(e.origin)) origin = e.origin;
    if (first && pending !== null) {
      // a player loaded on request: make sure it plays from where it was asked to
      var at = pending; pending = null;
      if (at) send("seekTo", [at, true]);
      send("playVideo");
    }
    var info = m.info || {};
    if (typeof info.playerState === "number") {
      playing = info.playerState === 1;
      document.body.classList.toggle("cd-playing", playing);
    }
    if (typeof info.currentTime === "number") follow(info.currentTime);
  });

  function follow(t) {
    // the last line that has started
    var i = -1;
    for (var k = 0; k < times.length; k++) {
      if (times[k] !== null && times[k] <= t + 0.25) i = k;
      else if (times[k] !== null && times[k] > t + 0.25) break;
    }
    if (i !== now) {
      if (now >= 0 && lines[now]) lines[now].classList.remove("is-now");
      if (i >= 0) lines[i].classList.add("is-now");
      now = i;
    }
    if (!playing) return;
    var c = -1;
    for (var j = 0; j < chapTimes.length; j++) {
      if (chapTimes[j] !== null && chapTimes[j] <= t + 0.25) c = j;
    }
    chaps.forEach(function (a, j) { a.classList.toggle("active", j === c); });
    if (window.cdTimeline) window.cdTimeline.set(c);
  }

  // A timestamp is a control. Keyboard reachable, with a label that says so.
  function arm(el, t) {
    if (t === null || !el) return;
    el.setAttribute("role", "button");
    el.setAttribute("tabindex", "0");
    el.setAttribute("aria-label", "Play from " + el.textContent.trim());
    el.classList.add("cd-seek");
    var go = function () { seek(t); };
    el.addEventListener("click", go);
    el.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); }
    });
  }
  lines.forEach(function (l, k) { arm(l.querySelector(".cd-ts"), times[k]); });
  [].forEach.call(document.querySelectorAll(".cd-block"), function (b) {
    var bt = b.querySelector(".cd-block-time");
    if (bt) arm(bt, secs(bt.textContent));
  });

  // The chapter timeline under the player seeks the video too. The stretch is
  // a link to its chapter; with the player here, the click plays that chapter
  // instead of scrolling away from the video.
  [].forEach.call(document.querySelectorAll(".cd-tl-seg"), function (s) {
    var t = Number(s.getAttribute("data-at"));
    if (isNaN(t)) return;
    s.addEventListener("click", function (e) { e.preventDefault(); seek(t); });
  });

  function seek(t) {
    if (!frame) {
      load(t);
    } else if (live) {
      send("seekTo", [t, true]);
      send("playVideo");
    } else {
      // No answer from the player: load it again at that second.
      var u = frame.src.split("?")[0] + "?enablejsapi=1&autoplay=1&start=" + Math.floor(t);
      frame.src = u;
    }
    follow(t);
    // Bring the video into view if it has scrolled away; smooth unless the
    // visitor asked for less motion.
    var r = player.getBoundingClientRect();
    if (r.bottom < 0 || r.top > innerHeight) {
      var still = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
      player.scrollIntoView({ block: "center", behavior: still ? "auto" : "smooth" });
    }
  }
})();
