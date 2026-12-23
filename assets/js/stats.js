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

  /* Private API: one request after another, retried when GoatCounter's limit (4 a second) is hit; repeats are reused for a minute */
  var line = Promise.resolve(), kept = {};
  function ask(url, tries) {
    var again = function () { return wait(900 + tries * 700).then(function () { return ask(url, tries + 1); }); };
    return fetch(url, { headers: { Authorization: "Bearer " + getKey(), "Content-Type": "application/json" } }).then(function (r) {
      if (r.ok) return r.json();
      if ((r.status === 429 || r.status >= 500) && tries < 5) return again();
      var e = new Error("GoatCounter answered " + r.status); e.status = r.status; throw e;
    }, function (e) { if (tries < 3) return again(); throw e; });
  }
  function api(path, params) {
    var url = CFG.site + "/api/v0/stats/" + path + "?" + new URLSearchParams(params), old = kept[url];
    if (old && Date.now() - old.at < 60000) return old.job;
    var job = line.then(function () { return ask(url, 0); });
    kept[url] = { at: Date.now(), job: job };
    job.catch(function () { delete kept[url]; });
    line = job.catch(function () {}).then(function () { return wait(300); });
    return job;
  }
  /* Days start at midnight in India, as on the GoatCounter dashboard; the API itself reads times as UTC */
  function midnight(d) { return new Date(iso(d) + "T00:00:00+05:30").toISOString().slice(0, 19) + "Z"; }
  function span(p) { return { start: midnight(p.start), end: midnight(p.end) }; }
  function trim(path) { return path.replace(/\/+$/, ""); }

  function fail(id) { $(id).innerHTML = '<p class="st-msg">Could not load this. Check your connection or ad blocker, then reload.</p>'; }

  function drawColumns(id, rows, head) {
    var max = Math.max.apply(null, rows.map(function (r) { return r.n; }).concat(1));
    var step = Math.pow(10, Math.floor(Math.log10(max))); if (max / step > 5) step *= 2; else if (max / step <= 2) step /= 2;
    step = Math.max(1, step); var top = Math.ceil(max / step) * step;
    var every = Math.ceil(rows.length / 8), all = rows.length <= 14, lines = "";
    for (var v = 0; v <= top; v += step) lines += '<span class="st-line" style="bottom:' + v / top * 100 + '%"><i>' + num(v) + "</i></span>";
    $(id).innerHTML =
      '<div class="st-plot"><div class="st-lines" aria-hidden="true">' + lines + '</div><div class="st-cols">' + rows.map(function (r, i) {
        var tip = r.label + ": " + num(r.n) + (r.n === 1 ? " visit" : " visits");
        return '<div class="st-col" tabindex="0" role="img" aria-label="' + esc(tip) + '" data-tip="' + esc(tip) + '">' +
          '<span class="st-fill" style="height:' + r.n / top * 100 + '%">' + (all && r.n ? "<b>" + num(r.n) + "</b>" : "") + "</span>" +
          ((rows.length - 1 - i) % every === 0 ? '<span class="st-x">' + esc(r.tick) + "</span>" : "") + "</div>";
      }).join("") + "</div></div>" +
      '<details class="st-table"><summary>Show as a table</summary><table><thead><tr><th scope="col">' + head + '</th><th scope="col">Visits</th></tr></thead><tbody>' +
      (head === "Day" ? rows.slice().reverse() : rows).map(function (r) { return "<tr><td>" + esc(r.label) + "</td><td>" + num(r.n) + "</td></tr>"; }).join("") + "</tbody></table></details>";
  }

  function flag(code) {
    return /^[A-Z]{2}$/.test(code || "") ? String.fromCodePoint(code.charCodeAt(0) + 127397, code.charCodeAt(1) + 127397) + " " : "";
  }
  function clean(rows) { return rows.filter(function (r) { return r.n > 0; }).sort(function (a, b) { return b.n - a.n; }); }

  /* One whole split into parts: the five largest get a colour, the rest become "Other" */
  function drawDonut(id, rows, empty) {
    rows = clean(rows);
    if (!rows.length) { $(id).innerHTML = '<p class="st-msg">' + (empty || "Nothing in this period yet.") + "</p>"; return; }
    var sum = rows.reduce(function (a, r) { return a + r.n; }, 0);
    if (rows.length > 6) rows = rows.slice(0, 5).concat({ name: "Other", n: rows.slice(5).reduce(function (a, r) { return a + r.n; }, 0), other: true });
    var R = 40, C = 2 * Math.PI * R, at = 0, gap = rows.length > 1 ? 1.6 : 0;
    var pct = function (n) { var p = n / sum * 100; return p < 1 ? "under 1%" : Math.round(p) + "%"; };
    var arcs = rows.map(function (r, i) {
      var len = r.n / sum * C, seg = '<circle class="st-arc ' + (r.other || i > 4 ? "s0" : "s" + (i + 1)) + '" cx="50" cy="50" r="' + R + '" stroke-dasharray="' + Math.max(0.6, len - gap) + " " + C + '" stroke-dashoffset="' + -at + '"><title>' + esc(r.name) + ": " + num(r.n) + " (" + pct(r.n) + ")</title></circle>";
      at += len; return seg;
    }).join("");
    $(id).innerHTML = '<div class="st-donut"><div class="st-ring"><svg viewBox="0 0 100 100" aria-hidden="true">' + arcs + '</svg><p><b>' + pct(rows[0].n) + "</b><span>" + esc(rows[0].name) + "</span></p></div>" +
      '<ul class="st-key">' + rows.map(function (r, i) {
        return '<li><i class="' + (r.other || i > 4 ? "s0" : "s" + (i + 1)) + '" aria-hidden="true"></i><span class="st-name">' + (r.flag ? '<span aria-hidden="true">' + r.flag + "</span>" : "") + esc(r.name) + '</span><span class="st-val">' + num(r.n) + " <small>" + pct(r.n) + "</small></span></li>";
      }).join("") + "</ul></div>";
  }

  /* The same site can arrive under several names (its app, its website, a tagged link) */
  function source(name) {
    var known = [[/^ig$|instagram/i, "Instagram"], [/reddit/i, "Reddit"], [/facebook|^fb$/i, "Facebook"], [/^t\.co$|twitter|^x\.com$/i, "X"], [/youtu/i, "YouTube"], [/linktr\.ee/i, "Linktree"], [/whatsapp|wa\.me/i, "WhatsApp"], [/threads\.(net|com)/i, "Threads"], [/pinterest/i, "Pinterest"], [/medium\.com/i, "Medium"]];
    if (!name) return "Direct or unknown";
    for (var i = 0; i < known.length; i++) if (known[i][0].test(name)) return known[i][1];
    return name.replace(/^www\./, "");
  }
  function merge(rows) {
    var by = {}, out = [];
    rows.forEach(function (r) { if (by[r.name]) by[r.name].n += r.n; else out.push(by[r.name] = { name: r.name, n: r.n }); });
    return out;
  }

  function drawBars(id, rows, empty) {
    rows = clean(rows);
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

  /* With the key: exact daily and hourly numbers in one request */
  function loadExact(p, me) {
    return api("total", span(p)).then(function (d) {
      if (me !== run) return;
      var by = {}, hours = [], total = Math.round((p.end - p.start) / 864e5), size = Math.max(1, Math.ceil(total / 30)), rows = [];
      for (var h = 0; h < 24; h++) hours.push(0);
      (d.stats || []).forEach(function (s) { by[s.day] = s.daily || 0; (s.hourly || []).forEach(function (n, i) { hours[i] += n; }); });
      for (var x = p.start; x < p.end; x = add(x, size)) {
        var n = 0, last = x;
        for (var k = 0; k < size && add(x, k) < p.end; k++) { last = add(x, k); n += by[iso(last)] || 0; }
        rows.push({ label: short(x) + (last > x ? " to " + short(last) : ""), tick: short(x), n: n });
      }
      drawColumns("st-days", rows, "Day");
      var name = function (i) { return (i % 12 || 12) + (i < 12 ? " am" : " pm"); };
      drawColumns("st-hours", hours.map(function (n, i) { return { label: name(i) + " to " + name((i + 1) % 24), tick: name(i), n: n }; }), "Hour");
      return true;
    });
  }

  function loadDays(p, me) {
    if (getKey()) return loadExact(p, me).catch(function () { return loadDaily(p, me); });
    return loadDaily(p, me);
  }
  function loadDaily(p, me) {
    var total = Math.round((p.end - p.start) / 864e5), size = Math.max(1, Math.ceil(total / 30)), slots = [];
    for (var d = p.start; d < p.end; d = add(d, size)) slots.push({ from: d, to: add(d, size) > p.end ? p.end : add(d, size) });
    return pool(slots, 3, function (s) { return count("TOTAL", s.from, s.to); }).then(function (ns) {
      if (me !== run) return;
      drawColumns("st-days", slots.map(function (s, i) {
        var last = add(s.to, -1), label = short(s.from) + (last > s.from ? " to " + short(last) : "");
        return { label: label, tick: short(s.from), n: ns[i] };
      }), "Day");
    }).catch(function () { if (me === run) fail("st-days"); });
  }

  /* With the key: every page that was read, in one request */
  function hits(p) {
    var q = span(p); q.limit = 100;
    return api("hits", q).then(function (d) {
      var known = {}; CFG.pages.forEach(function (x) { known[trim(x.path)] = x; });
      return (d.hits || []).filter(function (h) { return !h.event; }).map(function (h) {
        var x = known[trim(h.path)];
        return { name: x ? x.title : (h.title || h.path).replace(/ — Travel Train.*$/, ""), n: h.count, trip: !!(x && x.trip) };
      });
    });
  }
  function loadPages(p, me) {
    if (getKey()) return hits(p).then(function (rows) { if (me === run) drawBars("st-pages", rows); }).catch(function () { return countPages(p, me); });
    return countPages(p, me);
  }
  function countPages(p, me) {
    return pool(CFG.pages, 3, function (x) { return count(x.path, days ? p.start : null, p.end); }).then(function (ns) {
      if (me !== run) return;
      drawBars("st-pages", CFG.pages.map(function (x, i) { return { name: x.title, n: ns[i] }; }).sort(function (a, b) { return b.n - a.n; }));
    }).catch(function () { if (me === run) fail("st-pages"); });
  }

  function forget() { try { localStorage.removeItem(KEY); } catch (e) {} }
  function showKeyState(on) { $("st-details").hidden = !on; $("st-connect").hidden = on; $("st-forget").hidden = !on; $("st-lag").hidden = on; }

  function loadDetails(p, me) {
    if (!getKey()) { showKeyState(false); return Promise.resolve(); }
    var q = span(p); q.limit = 50;
    var parts = ["locations", "toprefs", "browsers", "systems", "sizes", "languages"], sizes = { phone: "Phones", largephone: "Large phones", tablet: "Tablets", desktop: "Computers", desktophd: "Large screens" };
    parts.forEach(function (x) { $("st-" + x).innerHTML = '<p class="st-msg">Loading…</p>'; });
    var refused = null;
    return Promise.all(parts.map(function (x) {
      return api(x, q).then(function (d) {
        if (me !== run) return;
        showKeyState(true);
        var rows = (d.stats || []).map(function (s) {
          var name = x === "toprefs" ? source(s.name) : s.name || "Unknown";
          if (x === "sizes") name = s.name || sizes[s.id] || "Unknown";
          return { name: name, n: s.count, flag: x === "locations" ? flag(s.id) : "" };
        }), off = "Nothing yet. Check that collecting this is switched on in GoatCounter's settings.", missing = 0;
        if (x === "toprefs") { drawBars("st-toprefs", merge(rows)); return; }
        if (x === "languages") rows = rows.filter(function (r) { if (/unknown/i.test(r.name)) { missing += r.n; return false; } return true; });
        drawDonut("st-" + x, rows, x === "languages" || x === "locations" ? off : "");
        if (missing && rows.length) $("st-languages").insertAdjacentHTML("beforeend", '<p class="st-msg st-foot">' + num(missing) + (missing === 1 ? " visit has" : " visits have") + " no language recorded.</p>");
      }).catch(function (e) { if (e.status === 401 || e.status === 403) refused = e.status; else if (me === run) fail("st-" + x); });
    })).then(function () {
      if (!refused || me !== run) return;
      forget(); showKeyState(false); load();
      $("st-key-error").textContent = refused === 401 ? "GoatCounter did not accept that key. Copy it again and retry." : "That key cannot read statistics. Tick that permission in GoatCounter and retry.";
      $("st-key-error").hidden = false;
    });
  }

  function load() {
    var me = ++run, p = period();
    loadTop();
    loadDays(p, me).then(function () { return loadPages(p, me); });
    loadDetails(p, me);
  }

  function start() {
    $("pin-gate").hidden = true; $("stats-dash").hidden = false;
    load();
  }

  function put(id, v) { $(id).textContent = typeof v === "number" ? num(v) : v; }
  function loadTop() {
    var t = add(new Date(), 0), dash = function (id) { return function () { put(id, "–"); }; };
    if (getKey()) {
      var all = { start: parse(CFG.since), end: add(t, 1) };
      return api("total", span(all)).then(function (d) {
        var by = {}, sum = 0, week = 0; (d.stats || []).forEach(function (s) { by[s.day] = s.daily || 0; sum += by[s.day]; });
        for (var i = 0; i < 7; i++) week += by[iso(add(t, -i))] || 0;
        put("stat-total", sum); put("stat-today", by[iso(t)] || 0); put("stat-week", week);
        return hits(all);
      }).then(function (rows) {
        var best = rows.filter(function (r) { return r.trip; }).sort(function (a, b) { return b.n - a.n; })[0]; put("stat-top", best ? best.name : "–");
      }).catch(countTop);
    }
    return countTop();
    function countTop() {
      count("TOTAL").then(function (n) { put("stat-total", n); }).catch(dash("stat-total"));
      count("TOTAL", t, add(t, 1)).then(function (n) { put("stat-today", n); }).catch(dash("stat-today"));
      count("TOTAL", add(t, -6), add(t, 1)).then(function (n) { put("stat-week", n); }).catch(dash("stat-week"));
      var trips = CFG.pages.filter(function (x) { return x.trip; });
      return pool(trips, 3, function (x) { return count(x.path); }).then(function (ns) {
        var best = ns.indexOf(Math.max.apply(null, ns)); put("stat-top", ns[best] ? trips[best].title : "–");
      }).catch(dash("stat-top"));
    }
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
    load();
  });
  $("st-forget").addEventListener("click", function () { forget(); showKeyState(false); load(); });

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
