/* /stats/ page. Totals, daily visits and page counts come from GoatCounter's public visitor counter.
   Countries, devices and referrers need the owner's API key, kept in this browser only. */
(function () {
  "use strict";
  var CFG = window.TT_STATS, PIN_HASH = "85d6385b945c0d602103db39b0b654b2af93b5127938e26a959c123f0789b948", KEY = "tt-goatcounter-key";
  var $ = function (id) { return document.getElementById(id); };
  var days = 30, run = 0;

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function num(n) { return n.toLocaleString("en-IN"); }
  function iso(d) { return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); }
  function add(d, n) { var x = new Date(d.getFullYear(), d.getMonth(), d.getDate()); x.setDate(x.getDate() + n); return x; }
  function parse(s) { var p = s.split("-"); return new Date(+p[0], p[1] - 1, +p[2]); }
  function short(d) { return d.toLocaleDateString("en-GB", { day: "numeric", month: "short" }); }
  function getKey() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function wait(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }

  /* Run jobs a few at a time, so GoatCounter is not flooded */
  function pool(items, size, fn) {
    var out = [], next = 0;
    function worker() { if (next >= items.length) return Promise.resolve(); var i = next++; return fn(items[i], i).then(function (v) { out[i] = v; return worker(); }); }
    var w = []; for (var k = 0; k < size; k++) w.push(worker());
    return Promise.all(w).then(function () { return out; });
  }

  /* Public counter. The end date is not included in the count. */
  function count(path, from, to, again) {
    var q = from ? "?start=" + iso(from) + "&end=" + iso(to) : "";
    return fetch(CFG.site + "/counter/" + encodeURIComponent(path) + ".json" + q).then(function (r) {
      if (r.status === 404) return 0;
      if (r.status === 429 && (again || 0) < 4) return wait(1100).then(function () { return count(path, from, to, (again || 0) + 1); });
      if (!r.ok) throw new Error("GoatCounter answered " + r.status);
      return r.json().then(function (d) { return parseInt(String(d.count).replace(/[^0-9]/g, ""), 10) || 0; });
    });
  }

  /* Private API, one request after another (it allows 4 a second) */
  var line = Promise.resolve();
  function api(path, params) {
    var job = line.then(function () {
      return fetch(CFG.site + "/api/v0/stats/" + path + "?" + new URLSearchParams(params), { headers: { Authorization: "Bearer " + getKey(), "Content-Type": "application/json" } });
    }).then(function (r) {
      if (!r.ok) { var e = new Error("GoatCounter answered " + r.status); e.status = r.status; throw e; }
      return r.json();
    });
    line = job.catch(function () {}).then(function () { return wait(280); });
    return job;
  }

  function fail(id) { $(id).innerHTML = '<p class="st-msg">Could not load this. Check your connection or ad blocker, then reload.</p>'; }

  function drawDays(rows) {
    var max = Math.max.apply(null, rows.map(function (r) { return r.n; }).concat(1));
    var step = Math.pow(10, Math.floor(Math.log10(max))); if (max / step > 5) step *= 2; else if (max / step <= 2) step /= 2;
    step = Math.max(1, step); var top = Math.ceil(max / step) * step;
    var every = Math.ceil(rows.length / 8), all = rows.length <= 14, lines = "";
    for (var v = 0; v <= top; v += step) lines += '<span class="st-line" style="bottom:' + v / top * 100 + '%"><i>' + num(v) + "</i></span>";
    $("st-days").innerHTML =
      '<div class="st-plot"><div class="st-lines" aria-hidden="true">' + lines + '</div><div class="st-cols">' + rows.map(function (r, i) {
        var tip = r.label + ": " + num(r.n) + (r.n === 1 ? " visit" : " visits");
        return '<div class="st-col" tabindex="0" role="img" aria-label="' + esc(tip) + '" data-tip="' + esc(tip) + '">' +
          '<span class="st-fill" style="height:' + r.n / top * 100 + '%">' + (all && r.n ? "<b>" + num(r.n) + "</b>" : "") + "</span>" +
          ((rows.length - 1 - i) % every === 0 ? '<span class="st-x">' + esc(r.tick) + "</span>" : "") + "</div>";
      }).join("") + "</div></div>" +
      '<details class="st-table"><summary>Show as a table</summary><table><thead><tr><th scope="col">Day</th><th scope="col">Visits</th></tr></thead><tbody>' +
      rows.slice().reverse().map(function (r) { return "<tr><td>" + esc(r.label) + "</td><td>" + num(r.n) + "</td></tr>"; }).join("") + "</tbody></table></details>";
  }

  function flag(code) {
    return /^[A-Z]{2}$/.test(code || "") ? String.fromCodePoint(code.charCodeAt(0) + 127397, code.charCodeAt(1) + 127397) + " " : "";
  }
  function drawBars(id, rows, empty) {
    rows = rows.filter(function (r) { return r.n > 0; });
    if (!rows.length) { $(id).innerHTML = '<p class="st-msg">' + (empty || "Nothing in this period yet.") + "</p>"; return; }
    var max = rows[0].n, sum = rows.reduce(function (a, r) { return a + r.n; }, 0);
    $(id).innerHTML = '<ul class="st-bars">' + rows.map(function (r) {
      var pc = r.n / sum * 100;
      return '<li><span class="st-name">' + (r.flag ? '<span aria-hidden="true">' + r.flag + "</span>" : "") + esc(r.name) + '</span><span class="st-val">' + num(r.n) +
        " <small>" + (pc < 1 ? "under 1" : Math.round(pc)) + '%</small></span><span class="st-track" aria-hidden="true"><span style="width:' + r.n / max * 100 + '%"></span></span></li>';
    }).join("") + "</ul>";
  }

  function period() {
    var end = add(new Date(), 1), since = parse(CFG.since), start = days ? add(end, -days) : since;
    return { start: start < since ? since : start, end: end };
  }

  function loadDays(p, me) {
    var total = Math.round((p.end - p.start) / 864e5), size = Math.max(1, Math.ceil(total / 30)), slots = [];
    for (var d = p.start; d < p.end; d = add(d, size)) slots.push({ from: d, to: add(d, size) > p.end ? p.end : add(d, size) });
    return pool(slots, 3, function (s) { return count("TOTAL", s.from, s.to); }).then(function (ns) {
      if (me !== run) return;
      drawDays(slots.map(function (s, i) {
        var last = add(s.to, -1), label = short(s.from) + (last > s.from ? " to " + short(last) : "");
        return { label: label, tick: short(s.from), n: ns[i] };
      }));
    }).catch(function () { if (me === run) fail("st-days"); });
  }

  function loadPages(p, me) {
    return pool(CFG.pages, 3, function (x) { return count(x.path, days ? p.start : null, p.end); }).then(function (ns) {
      if (me !== run) return;
      drawBars("st-pages", CFG.pages.map(function (x, i) { return { name: x.title, n: ns[i] }; }).sort(function (a, b) { return b.n - a.n; }));
    }).catch(function () { if (me === run) fail("st-pages"); });
  }

  function forget() { try { localStorage.removeItem(KEY); } catch (e) {} }
  function showKeyState(on) { $("st-details").hidden = !on; $("st-connect").hidden = on; $("st-forget").hidden = !on; }

  function loadDetails(p, me) {
    if (!getKey()) { showKeyState(false); return Promise.resolve(); }
    var q = { start: iso(p.start) + "T00:00:00Z", end: iso(p.end) + "T00:00:00Z", limit: 10 };
    var parts = ["locations", "toprefs", "browsers", "systems", "sizes", "languages"], sizes = { phone: "Phones", largephone: "Large phones", tablet: "Tablets", desktop: "Computers", desktophd: "Large screens" };
    parts.forEach(function (x) { $("st-" + x).innerHTML = '<p class="st-msg">Loading…</p>'; });
    var refused = null;
    return Promise.all(parts.map(function (x) {
      return api(x, q).then(function (d) {
        if (me !== run) return;
        showKeyState(true);
        drawBars("st-" + x, (d.stats || []).map(function (s) {
          var name = s.name || (x === "toprefs" ? "Direct or unknown" : "Unknown");
          if (x === "sizes") name = s.name || sizes[s.id] || "Unknown";
          return { name: name, n: s.count, flag: x === "locations" ? flag(s.id) : "" };
        }), x === "languages" || x === "locations" ? "Nothing yet. Check that collecting this is switched on in GoatCounter's settings." : "");
      }).catch(function (e) { if (e.status === 401 || e.status === 403) refused = e.status; else if (me === run) fail("st-" + x); });
    })).then(function () {
      if (!refused || me !== run) return;
      forget(); showKeyState(false);
      $("st-key-error").textContent = refused === 401 ? "GoatCounter did not accept that key. Copy it again and retry." : "That key cannot read statistics. Tick that permission in GoatCounter and retry.";
      $("st-key-error").hidden = false;
    });
  }

  function load() {
    var me = ++run, p = period();
    loadDays(p, me).then(function () { return loadPages(p, me); });
    loadDetails(p, me);
  }

  function start() {
    $("pin-gate").hidden = true; $("stats-dash").hidden = false;
    var t = add(new Date(), 0), put = function (id) { return function (n) { $(id).textContent = num(n); }; }, dash = function (id) { return function () { $(id).textContent = "–"; }; };
    count("TOTAL").then(put("stat-total")).catch(dash("stat-total"));
    count("TOTAL", t, add(t, 1)).then(put("stat-today")).catch(dash("stat-today"));
    count("TOTAL", add(t, -6), add(t, 1)).then(put("stat-week")).catch(dash("stat-week"));
    var trips = CFG.pages.filter(function (x) { return x.trip; });
    pool(trips, 3, function (x) { return count(x.path); }).then(function (ns) {
      var best = ns.indexOf(Math.max.apply(null, ns)); $("stat-top").textContent = ns[best] ? trips[best].title : "–";
    }).catch(dash("stat-top"));
    load();
  }

  document.querySelectorAll(".st-range button").forEach(function (b) {
    b.addEventListener("click", function () {
      days = +b.getAttribute("data-days");
      document.querySelectorAll(".st-range button").forEach(function (o) { o.setAttribute("aria-pressed", String(o === b)); });
      load();
    });
  });
  $("st-key-form").addEventListener("submit", function (e) {
    e.preventDefault();
    var k = $("st-key").value.trim(); if (!k) return;
    try { localStorage.setItem(KEY, k); } catch (x) {}
    $("st-key").value = ""; $("st-key-error").hidden = true;
    loadDetails(period(), run);
  });
  $("st-forget").addEventListener("click", function () { forget(); showKeyState(false); });

  function sha256(text) {
    return crypto.subtle.digest("SHA-256", new TextEncoder().encode(text)).then(function (b) {
      return Array.from(new Uint8Array(b)).map(function (x) { return x.toString(16).padStart(2, "0"); }).join("");
    });
  }
  if (sessionStorage.getItem("tt-stats") === "1") start();
  $("pin-form").addEventListener("submit", function (e) {
    e.preventDefault();
    sha256($("pin-input").value.trim()).then(function (h) {
      if (h === PIN_HASH) { sessionStorage.setItem("tt-stats", "1"); start(); } else $("pin-error").hidden = false;
    });
  });
})();
