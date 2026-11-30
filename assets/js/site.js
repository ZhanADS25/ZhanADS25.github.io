/* Baltabay Zhan — portfolio scripts (no dependencies) */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------- paper / blueprint view ---------- */
  var vt = $("#viewToggle");
  function setView(v) {
    document.documentElement.setAttribute("data-view", v);
    if (vt) {
      vt.setAttribute("aria-pressed", String(v === "blueprint"));
      vt.textContent = v === "blueprint" ? "Paper view" : "Blueprint view";
    }
    try { localStorage.setItem("view", v); } catch (e) {}
  }
  var saved = "paper";
  try { saved = localStorage.getItem("view") || "paper"; } catch (e) {}
  setView(saved);
  if (vt) vt.addEventListener("click", function () {
    setView(document.documentElement.getAttribute("data-view") === "blueprint" ? "paper" : "blueprint");
  });

  /* ---------- portfolio filters ---------- */
  var filters = $("#filters");
  if (filters) {
    filters.addEventListener("click", function (e) {
      var b = e.target.closest("button[data-f]");
      if (!b) return;
      var f = b.getAttribute("data-f");
      $$("button", filters).forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
      $$(".pitem").forEach(function (li) {
        li.hidden = !(f === "All" || li.getAttribute("data-field") === f);
      });
    });
  }

  /* ---------- conveyor simulation (top view) ---------- */
  var svg = $("#conveyor");
  if (!svg) return;
  var NS = "http://www.w3.org/2000/svg";
  var layer = $("#cubes", svg), marks = $("#beltMarks", svg);
  var f1 = $("#flap1", svg), f2 = $("#flap2", svg), led = $("#sensorLed", svg);
  var cnt = { r: $("#cntR", svg), g: $("#cntG", svg), b: $("#cntB", svg) };
  var counts = { r: 0, g: 0, b: 0 };
  var COLOR = { r: "var(--c-red)", g: "var(--c-green)", b: "var(--c-blue)" };
  var TARGET = { g: [446, 60], b: [626, 292], r: [762, 180] };
  var SPEED = 85, S = 24;
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;

  var slats = [];
  for (var x = 70; x < 710; x += 32) {
    var l = document.createElementNS(NS, "line");
    l.setAttribute("y1", 140); l.setAttribute("y2", 220);
    marks.appendChild(l); slats.push({ el: l, x: x });
  }
  var beltOffset = 0, cubes = [], a1 = 0, a2 = 0, spawnT = 0, last = 0, running = false, seq = [];

  function nextColor() {
    if (!seq.length) seq = ["r", "g", "b", "g", "b", "r"].sort(function () { return Math.random() - 0.5; });
    return seq.pop();
  }
  function place(k) {
    k.el.setAttribute("x", k.x - S / 2); k.el.setAttribute("y", k.y - S / 2);
    k.el.setAttribute("opacity", Math.max(0, k.alpha));
  }
  function spawn(c, x0) {
    var el = document.createElementNS(NS, "rect");
    el.setAttribute("width", S); el.setAttribute("height", S);
    el.setAttribute("rx", 2); el.setAttribute("fill", COLOR[c]);
    layer.appendChild(el);
    var k = { c: c, x: x0, y: 180, state: "belt", el: el, alpha: 1 };
    cubes.push(k); place(k); return k;
  }
  function flap(el, px, py, deg, dir) {
    var r = deg * Math.PI / 180;
    el.setAttribute("x2", px + 100 * Math.cos(r));
    el.setAttribute("y2", py + dir * 100 * Math.sin(r));
  }
  function step(dt) {
    beltOffset = (beltOffset + SPEED * dt) % 32;
    slats.forEach(function (s) {
      var xx = 70 + ((s.x - 70 + beltOffset) % 640);
      s.el.setAttribute("x1", xx); s.el.setAttribute("x2", xx);
    });
    spawnT -= dt;
    if (spawnT <= 0) { spawn(nextColor(), 62); spawnT = 1.75; }

    var want1 = false, want2 = false, ledColor = null;
    cubes.forEach(function (k) {
      if (k.state === "belt") {
        k.x += SPEED * dt;
        if (k.c === "g" && k.x > 285) want1 = true;
        if (k.c === "b" && k.x > 465) want2 = true;
        if (k.c === "g" && k.x >= 355) k.state = "off";
        if (k.c === "b" && k.x >= 535) k.state = "off";
        if (k.c === "r" && k.x >= 720) k.state = "off";
      } else if (k.state === "off") {
        if (k.c === "g" && k.y > 136) want1 = true;
        if (k.c === "b" && k.y < 224) want2 = true;
        var t = TARGET[k.c], dx = t[0] - k.x, dy = t[1] - k.y, d = Math.hypot(dx, dy), v = SPEED * 1.15 * dt;
        if (d <= v) { k.x = t[0]; k.y = t[1]; k.state = "in"; counts[k.c]++; cnt[k.c].textContent = counts[k.c]; }
        else { k.x += dx / d * v; k.y += dy / d * v; }
      } else {
        k.alpha -= dt * 2.5;
      }
      if (k.state === "belt" && Math.abs(k.x - 235) < 14) ledColor = COLOR[k.c];
      place(k);
    });
    cubes = cubes.filter(function (k) { if (k.alpha <= 0) { k.el.remove(); return false; } return true; });
    a1 += ((want1 ? 45 : 0) - a1) * Math.min(1, dt * 10);
    a2 += ((want2 ? 45 : 0) - a2) * Math.min(1, dt * 10);
    flap(f1, 330, 220, a1, -1);
    flap(f2, 510, 140, a2, 1);
    led.setAttribute("fill", ledColor || "var(--sheet)");
  }
  function frame(t) {
    if (!running) return;
    var dt = last ? Math.min(0.05, (t - last) / 1000) : 0;
    last = t; step(dt);
    requestAnimationFrame(frame);
  }
  function start() { if (running || reduce) return; running = true; last = 0; requestAnimationFrame(frame); }
  function stop() { running = false; }

  if (reduce) {
    spawn("r", 160);
    var g = spawn("g", 380); g.y = 150; place(g);
    spawn("b", 470);
    flap(f1, 330, 220, 45, -1);
    led.setAttribute("fill", "var(--c-red)");
    return;
  }
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(function (es) { es.forEach(function (e) { e.isIntersecting ? start() : stop(); }); }).observe(svg);
  } else { start(); }
  document.addEventListener("visibilitychange", function () { document.hidden ? stop() : start(); });
})();
