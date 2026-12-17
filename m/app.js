(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var json = function (id) { var e = document.getElementById(id); try { return e ? JSON.parse(e.textContent) : null; } catch (x) { return null; } };

  /* ---- phone only: block big screens with a mouse unless previewing */
  var desk = window.matchMedia("(min-width: 900px) and (pointer: fine)").matches, preview = false;
  try { preview = sessionStorage.getItem("sl-preview") === "1" || /[?&]preview=1/.test(location.search); } catch (e) {}
  if (desk && !preview) {
    var b = $(".deskblock"); if (b) b.hidden = false;
    var pb = $("#preview"); if (pb) pb.addEventListener("click", function () { try { sessionStorage.setItem("sl-preview", "1"); } catch (e) {} b.hidden = true; });
  }


  /* ---- full-screen sheet (menus) and in-app PDF viewer */
  var sheet = null, lastFocus = null;
  function closeSheet() { if (sheet) { sheet.remove(); sheet = null; document.documentElement.classList.remove("lock"); if (lastFocus) try { lastFocus.focus(); } catch (e) {} } }
  function openSheet(title, inner, cls) {
    closeSheet(); lastFocus = document.activeElement;
    sheet = document.createElement("div"); sheet.className = "sheet " + (cls || ""); sheet.setAttribute("role", "dialog"); sheet.setAttribute("aria-modal", "true");
    sheet.innerHTML = '<div class="sheet-bar"><button type="button" class="sheet-x" aria-label="Close">&larr; Close</button><span class="sheet-t">' + esc(title) + '</span><span class="sheet-tools"></span></div><div class="sheet-body"></div>';
    document.body.appendChild(sheet); document.documentElement.classList.add("lock");
    $(".sheet-x", sheet).addEventListener("click", closeSheet);
    if (inner) $(".sheet-body", sheet).innerHTML = inner;
    return sheet;
  }
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeSheet(); });
  document.addEventListener("click", function (e) {
    var m = e.target.closest && e.target.closest("[data-menu]");
    if (m && m.tagName === "A") {
      e.preventDefault();
      var t = document.getElementById(m.getAttribute("data-menu")); if (!t) return;
      var card = m.closest(".rc"), name = card && $("h3", card) ? $("h3", card).textContent : "Menu";
      var sh = openSheet(name, '<div class="rm-card">' + t.innerHTML + "</div>", "menu-sheet");
      var tt = $(".rm-title", sh); if (tt) tt.remove(); annotate(sh);
      return;
    }
    var a = e.target.closest && e.target.closest('a[href$=".pdf"]');
    if (a && !a.hasAttribute("data-enc")) {
      e.preventDefault();
      var tl = a.querySelector("b,strong"); openPdf(a.href, tl ? tl.textContent : a.textContent.trim().split("\n")[0] || "Document");
    }
  });
  var pdfLib = null;
  function loadPdf() {
    if (!pdfLib) pdfLib = import("./pdfjs/pdf.min.mjs").then(function (m) { m.GlobalWorkerOptions.workerSrc = new URL("./pdfjs/pdf.worker.min.mjs", location.href).href; return m; });
    return pdfLib;
  }
  async function openPdf(src, title) {
    var sh = openSheet(title, '<p class="muted pdf-msg">Opening...</p>', "pdf-sheet");
    var tools = $(".sheet-tools", sh);
    var body = $(".sheet-body", sh), msg = $(".pdf-msg", sh), zoom = 1;
    try {
      var data;
      if (typeof src === "string") { var r = await fetch(src); if (!r.ok) throw 0; data = new Uint8Array(await r.arrayBuffer()); } else data = src;
      var lib = await loadPdf();
      var doc = await lib.getDocument({ data: data.slice() }).promise;
      if (!sheet || sheet !== sh) return;
      body.innerHTML = ""; var wrap = document.createElement("div"); wrap.className = "pdf-pages"; body.appendChild(wrap);
      tools.innerHTML = '<button type="button" data-z="-1" aria-label="Zoom out">&minus;</button><button type="button" data-z="1" aria-label="Zoom in">+</button>';
      tools.addEventListener("click", function (e) {
        var z = e.target.getAttribute && e.target.getAttribute("data-z"); if (!z) return;
        zoom = Math.max(1, Math.min(3, zoom + (+z) * 0.5)); wrap.style.width = (zoom * 100) + "%";
      });
      var dpr = Math.min(window.devicePixelRatio || 2, 3), w = Math.min(body.clientWidth || 393, 700) * dpr * 1.6;
      for (var i = 1; i <= doc.numPages; i++) {
        var pg = await doc.getPage(i), vp0 = pg.getViewport({ scale: 1 }), sc = w / vp0.width, vp = pg.getViewport({ scale: sc });
        var cv = document.createElement("canvas"); cv.width = vp.width; cv.height = vp.height; wrap.appendChild(cv);
        await pg.render({ canvasContext: cv.getContext("2d"), viewport: vp }).promise;
        if (!sheet || sheet !== sh) return;
      }
    } catch (err) {
      body.innerHTML = '<p class="muted" style="padding:20px">Could not open this file. Open it once with signal and it will work offline.</p>';
    }
  }
  window.slOpenPdf = openPdf;

  /* ---- live rate ticker (every page) and INR next to every LKR price */
  var FXKEY = "sl-fx", LIVE = { rates: null, live: false, t: 0 };
  function fxFmt(n, d) { return n.toLocaleString("en-IN", { maximumFractionDigits: d }); }
  function lkrToInr() { var r = LIVE.rates; return r && r.INR && r.LKR ? r.INR / r.LKR : 0; }
  function annotate(root) {
    var k = lkrToInr(); if (!k || !root) return;
    var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null), nodes = [], n;
    while ((n = w.nextNode())) {
      if (!/LKR\s?\d/.test(n.nodeValue)) continue;
      var pe = n.parentNode; if (pe.closest && pe.closest("script,style,template,.vault,.fxcard,.ticker,.inr,textarea,input,[data-noinr]")) continue;
      nodes.push(n);
    }
    var re = /LKR\s?(\d[\d,]*(?:\.\d+)?)(?:\s*(?:to|-|–)\s*(\d[\d,]*(?:\.\d+)?))?/g;
    nodes.forEach(function (tn) {
      var t = tn.nodeValue, out = document.createDocumentFragment(), last = 0, m, changed = false;
      re.lastIndex = 0;
      while ((m = re.exec(t))) {
        var end = re.lastIndex, blk = tn.parentNode.closest ? tn.parentNode.closest("p,li,dd,td,div,h3,h4,summary,article,section") : null;
        var full = blk ? blk.textContent : t, pos = full.indexOf(t); if (pos < 0) pos = 0;
        var win = full.slice(Math.max(0, pos + m.index - 60), pos + end + 40);
        if (/\u20b9|INR/.test(win)) continue;
        var a = parseFloat(m[1].replace(/,/g, "")) * k, b = m[2] ? parseFloat(m[2].replace(/,/g, "")) * k : 0;
        if (!(a >= 1)) continue;
        var txt = "(₹" + fxFmt(Math.round(a), 0) + (b ? " to ₹" + fxFmt(Math.round(b), 0) : "") + ")";
        out.appendChild(document.createTextNode(t.slice(last, end)));
        var sp = document.createElement("span"); sp.className = "inr"; sp.textContent = " " + txt; out.appendChild(sp);
        last = end; changed = true;
      }
      if (!changed) return;
      out.appendChild(document.createTextNode(t.slice(last))); tn.parentNode.replaceChild(out, tn);
    });
  }
  window.slAnnotate = annotate;
  function paintTicker() {
    var tk = $(".ticker"); if (!tk || !LIVE.rates) return;
    var r = LIVE.rates, usdInr = r.INR, usdLkr = r.LKR, inrLkr = r.LKR / r.INR, lkrInr = r.INR / r.LKR;
    var items = [["USD", "₹" + fxFmt(usdInr, 2)], ["USD", "LKR " + fxFmt(usdLkr, 2)], ["INR", "LKR " + fxFmt(inrLkr, 3)], ["LKR", "₹" + fxFmt(lkrInr, 4)], ["₹1,000", "LKR " + fxFmt(inrLkr * 1000, 0)], ["LKR 1,000", "₹" + fxFmt(lkrInr * 1000, 0)]];
    var html = items.map(function (i) { return "<span><i>" + esc(i[0]) + "</i> <b>" + esc(i[1]) + "</b></span>"; }).join("");
    $(".tk-run", tk).innerHTML = "<div>" + html + "</div><div aria-hidden=\"true\">" + html + "</div>";
    $(".tk-badge", tk).textContent = LIVE.live ? "Live" : "Saved"; tk.classList.toggle("off", !LIVE.live);
  }
  (function () {
    var tk = document.createElement("div"); tk.className = "ticker"; tk.setAttribute("role", "status"); tk.setAttribute("aria-label", "Exchange rates");
    tk.innerHTML = '<span class="tk-badge">Live</span><div class="tk-run"></div>'; document.body.insertBefore(tk, document.body.firstChild);
    var fb = window.RATES || { INR: 92.08, LKR: 333.21 };
    LIVE.rates = { USD: 1, INR: fb.INR, LKR: fb.LKR };
    try { var sv = JSON.parse(localStorage.getItem(FXKEY)); if (sv && sv.rates && sv.rates.INR) LIVE.rates = sv.rates; } catch (e) {}
    paintTicker(); annotate($("main"));
    function pull() {
      fetch("https://open.er-api.com/v6/latest/USD", { cache: "no-store" }).then(function (r) { return r.json(); }).then(function (d) {
        if (d.result !== "success") throw 0;
        var before = lkrToInr(); LIVE.rates = d.rates; LIVE.live = true;
        try { localStorage.setItem(FXKEY, JSON.stringify({ rates: d.rates, t: d.time_last_update_unix })); } catch (e) {}
        paintTicker();
        if (Math.abs(lkrToInr() - before) / (before || 1) > 0.002) { $$(".inr").forEach(function (x) { var p = x.parentNode; x.replaceWith(document.createTextNode("")); }); annotate($("main")); }
      }).catch(function () { LIVE.live = false; paintTicker(); });
    }
    pull(); setInterval(pull, 300000);
    document.addEventListener("visibilitychange", function () { if (!document.hidden) pull(); });
  })();

  /* ---- time helpers (Sri Lanka time) */
  var TZ = "Asia/Colombo";
  function slNow() {
    var p = new Intl.DateTimeFormat("en-GB", { timeZone: TZ, year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit", hour12: false }).formatToParts(new Date()), o = {};
    p.forEach(function (x) { o[x.type] = x.value; });
    return { y: +o.year, m: +o.month, d: +o.day, min: (+o.hour % 24) * 60 + (+o.minute) };
  }
  function dayDiff() { var n = slNow(); return Math.round((Date.UTC(n.y, n.m - 1, n.d) - Date.UTC(2027, 2, 13)) / 864e5); }
  function toMin(t) { var m = /(\d{1,2}):(\d{2})/.exec(t || ""); return m ? (+m[1]) * 60 + (+m[2]) : null; }
  var fmtDate = function (iso) { return new Date(iso).toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric", timeZone: "Asia/Kolkata" }); };

  /* ---- Today */
  var trip = json("trip-data"), rem = json("rem-data");
  var box = $("#today");
  if (box && trip) {
    var diff = dayDiff(), html = "";
    if (diff < 0) {
      html = '<span class="lbl">Countdown</span><span class="big">' + (-diff) + ' day' + (diff === -1 ? "" : "s") + ' to go</span><p class="muted">Sat 13 March 2027, landing in Colombo at 12:25.</p><a class="act" href="days.html">See the 9 days</a>';
      $$(".day").forEach(function () {});
    } else if (diff <= 8) {
      var d = trip[diff], now = slNow().min, nextIdx = -1;
      d.stops.forEach(function (s, i) { var m = toMin(s.t); if (nextIdx < 0 && m != null && m >= now - 20) nextIdx = i; });
      var items = d.stops.map(function (s, i) {
        var tag = s.kind === "food" ? ' <span class="pill food">Eat</span>' : (s.kind === "stay" ? ' <span class="pill stay">Stay</span>' : "");
        return '<li' + (i === nextIdx ? ' class="now"' : "") + '><span class="t">' + esc(s.t) + '</span><span><b>' + esc(s.name) + '</b>' + tag + (i === nextIdx ? ' <span class="pill next">Next</span>' : "") + (s.dur ? '<small>' + esc(s.dur) + '</small>' : "") + '</span></li>';
      }).join("");
      html = '<span class="lbl">Today · Day ' + d.n + ' of 9 · ' + esc(d.date) + '</span><span class="big">' + esc(d.title) + '</span><p class="muted">' + esc(d.how) + '</p>' +
        '<div class="actions"><a class="act primary" target="_blank" rel="noopener" href="' + esc(d.gmaps) + '">Open live route</a><a class="act" href="day-' + d.n + '.html">Full plan</a><a class="act" href="day-' + d.n + '.html#eat">Eat</a></div><ol class="nextlist">' + items + '</ol>';
      $$(".day").forEach(function (a) { if (+a.getAttribute("data-day") === d.n) a.classList.add("now"); });
    } else {
      html = '<span class="lbl">Trip finished</span><span class="big">Welcome home</span>';
    }
    box.innerHTML = html;
  }
  $$(".day[data-date]").forEach(function (a) { var df = dayDiff(); if (df >= 0 && df <= 8 && +a.getAttribute("data-day") === df + 1) a.classList.add("now"); });

  /* ---- coming up (home) and reminders page */
  function remList(el, list, mode) {
    var nowMs = Date.now();
    el.innerHTML = list.map(function (r) {
      var at = new Date(r.at).getTime(), until = r.until ? new Date(r.until).getTime() : null;
      var days = Math.ceil((at - nowMs) / 864e5), open = at <= nowMs && until && until > nowMs, past = !open && at < nowMs;
      var cd = open ? '<b>Open</b>until ' + new Date(r.until).toLocaleDateString("en-GB", { day: "numeric", month: "short", timeZone: "Asia/Kolkata" }) : past ? '<b>Done</b>passed' : days <= 0 ? '<b>Today</b>' : '<b>' + days + '</b>day' + (days === 1 ? "" : "s");
      return '<article class="ritem' + (past ? " past" : "") + (!past && days <= 7 ? " soon" : "") + '"><header><div><span class="cat ' + esc(r.cat) + '">' + esc(r.cat) + '</span><h3>' + esc(r.title) + '</h3></div><div class="cd">' + cd + '</div></header><div class="body"><div class="when">' + esc(r.when) + '</div>' + esc(r.detail) +
        (r.link ? '<br><a class="go" target="_blank" rel="noopener" href="' + esc(r.link) + '">' + esc(r.linkText || r.link) + '</a>' : "") + '</div></article>';
    }).join("") || '<p class="muted">Nothing to show.</p>';
  }
  if (rem) {
    var sorted = rem.slice().sort(function (a, b) { return new Date(a.at) - new Date(b.at); });
    var upcoming = sorted.filter(function (r) { return (r.until ? new Date(r.until) : new Date(r.at)).getTime() > Date.now(); });
    var up = $("#upnext"); if (up) remList(up, upcoming.slice(0, 3));
    var rn = $("#rem-next"); if (rn) remList(rn, upcoming.slice(0, 3));
    var ra = $("#rem-all"); if (ra) remList(ra, sorted);
  }
  $$("[data-tz]").forEach(function (e) { var f = function () { e.textContent = new Date().toLocaleTimeString("en-GB", { timeZone: e.getAttribute("data-tz"), hour12: false, hour: "2-digit", minute: "2-digit" }); }; f(); setInterval(f, 15000); });

  /* ---- search (eat, activities) */
  var q = $("#q");
  if (q) {
    var cards = $$(".rc"), qn = $("#qn");
    q.addEventListener("input", function () {
      var t = q.value.trim().toLowerCase(), shown = 0;
      cards.forEach(function (c) { var ok = !t || c.textContent.toLowerCase().indexOf(t) > -1; c.classList.toggle("hide", !ok); if (ok) shown++; });
      $$("section.city").forEach(function (s) { s.classList.toggle("hide", !!t && !$$(".rc:not(.hide)", s).length); });
      qn.textContent = t ? shown + " match" + (shown === 1 ? "" : "es") : "";
    });
    /* open a card from a link like #cafe-soul-ella */
    if (location.hash) { var tg = document.getElementById(location.hash.slice(1)); if (tg) setTimeout(function () { tg.scrollIntoView(); }, 50); }
  }

  /* ---- routes tabs */
  if (document.body.classList.contains("routes")) {
    var panels = $$(".rpanel"), chips = $$(".rchips a");
    var show = function (n) {
      panels.forEach(function (p) { p.classList.toggle("on", +p.getAttribute("data-n") === n); });
      chips.forEach(function (c) { c.classList.toggle("on", +c.getAttribute("data-d") === n); });
      var c = chips[n - 1]; if (c && c.scrollIntoView) c.scrollIntoView({ inline: "center", block: "nearest" });
    };
    var start = 1, m = /#day-(\d)/.exec(location.hash); if (m) start = +m[1]; else { var df = dayDiff(); if (df >= 0 && df <= 8) start = df + 1; }
    chips.forEach(function (c) { c.addEventListener("click", function (e) { e.preventDefault(); history.replaceState(null, "", "#day-" + c.getAttribute("data-d")); show(+c.getAttribute("data-d")); window.scrollTo(0, 0); }); });
    show(start);
  }

  /* ---- wallet tabs */
  if (document.body.classList.contains("wallet")) {
    var tabs = $$(".seg a"), tsecs = $$(".wtab");
    var pick = function () {
      var t = (location.hash || "#tickets").slice(1); if (!$("#" + t) || !$("#" + t).classList.contains("wtab")) t = "tickets";
      tsecs.forEach(function (s) { s.hidden = s.id !== t; }); tabs.forEach(function (a) { a.classList.toggle("on", a.getAttribute("data-t") === t); });
    };
    window.addEventListener("hashchange", pick); pick();
  }

  /* ---- currency */
  if ($("#fx-amt")) {
    var R = null, T = 0, STALE = false, KEY = "sl-fx";
    var FL = { USD: "../assets/images/flags/us.svg", INR: "../assets/images/flags/in.svg", LKR: "../assets/images/flags/lk.svg" };
    var rate = function (a, b) { return a === b ? 1 : R[b] / R[a]; };
    var fmt = function (n) { return n >= 100 ? n.toLocaleString("en-IN", { maximumFractionDigits: 2 }) : n.toLocaleString("en-IN", { maximumFractionDigits: 4 }); };
    var render = function () {
      if (!R) return;
      $$("[data-fx]").forEach(function (e) { var p = e.getAttribute("data-fx").split("-"); e.textContent = fmt(rate(p[0], p[1])); });
      var v = parseFloat($("#fx-amt").value) || 0;
      $("#fx-out").textContent = fmt(v * rate($("#fx-from").value, $("#fx-to").value));
      $("#fl-a").src = FL[$("#fx-from").value]; $("#fl-b").src = FL[$("#fx-to").value];
      $("#fx-note").textContent = (STALE ? "No signal, showing the last saved rate from " : "Mid-market rate, last updated ") + T + ". Cards and banks add their own margin.";
      var sp = $("#fx-split"); if (sp && !sp.hidden && sp.getAttribute("data-v")) split(+sp.getAttribute("data-v"));
    };
    var split = function (lkr) {
      var inr = lkr * rate("LKR", "INR"), sp = $("#fx-split");
      sp.setAttribute("data-v", lkr); sp.hidden = false;
      sp.innerHTML = '<b>LKR ' + lkr.toLocaleString("en-IN") + '</b> is about <b>₹' + fmt(inr) + '</b><br><span class="muted">Each of the 3 of us pays about ₹' + fmt(inr / 3) + ' (LKR ' + fmt(lkr / 3) + ')</span>';
    };
    var setRates = function (rates, label, stale) { R = rates; T = label; STALE = stale; render(); };
    ["#fx-amt", "#fx-from", "#fx-to"].forEach(function (s) { $(s).addEventListener("input", render); });
    $("#fx-swap").addEventListener("click", function () { var a = $("#fx-from").value; $("#fx-from").value = $("#fx-to").value; $("#fx-to").value = a; render(); });
    $$("#fx-quick button").forEach(function (bt) { bt.addEventListener("click", function () { $$("#fx-quick button").forEach(function (x) { x.classList.remove("on"); }); bt.classList.add("on"); split(+bt.getAttribute("data-v")); }); });
    var fb = window.RATES || { USD: 1, INR: 92, LKR: 333, asof: "" };
    setRates({ USD: 1, INR: fb.INR, LKR: fb.LKR }, fb.asof + " (built in)", true);
    try { var sv = JSON.parse(localStorage.getItem(KEY)); if (sv && sv.rates) setRates(sv.rates, new Date(sv.t * 1000).toLocaleString("en-GB", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" }), true); } catch (e) {}
    fetch("https://open.er-api.com/v6/latest/USD").then(function (r) { return r.json(); }).then(function (d) {
      if (d.result !== "success") throw 0;
      try { localStorage.setItem(KEY, JSON.stringify({ rates: d.rates, t: d.time_last_update_unix })); } catch (e) {}
      setRates(d.rates, new Date(d.time_last_update_unix * 1000).toLocaleString("en-GB", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" }), false);
    }).catch(function () {});
  }

  /* ---- tickets vault (same encrypted data and password as the website) */
  var DATA = window.BK_DATA;
  if (DATA && $("#lockform")) {
    var BASE = "../assets/plans/bookings/", LOGO = "../assets/images/indigo-logo.png";
    var b64 = function (s) { var b = atob(s), u = new Uint8Array(b.length); for (var i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return u; };
    var dec = async function (buf, pin) {
      var salt = buf.slice(0, 16), iv = buf.slice(16, 28), ct = buf.slice(28);
      var km = await crypto.subtle.importKey("raw", new TextEncoder().encode(pin), "PBKDF2", false, ["deriveKey"]);
      var key = await crypto.subtle.deriveKey({ name: "PBKDF2", salt: salt, iterations: 600000, hash: "SHA-256" }, km, { name: "AES-GCM", length: 256 }, false, ["decrypt"]);
      return new Uint8Array(await crypto.subtle.decrypt({ name: "AES-GCM", iv: iv }, key, ct));
    };
    /* every table becomes clean cards: title, money boxes, notes, buttons */
    var cardify = function (tbl) {
      var heads = [];
      $$("thead th", tbl).forEach(function (th) { var n = +(th.getAttribute("colspan") || 1); for (var k = 0; k < n; k++) heads.push(th.textContent.trim()); });
      var wrap = document.createElement("div"); wrap.className = "cards";
      $$("tbody tr", tbl).forEach(function (tr) {
        var tds = $$("td", tr); if (!tds.length) return;
        if (tr.classList.contains("band") || tds.length === 1) { var bh = document.createElement("h4"); bh.className = "bandh"; bh.textContent = tds[0].textContent.trim(); wrap.appendChild(bh); return; }
        var card = document.createElement("div"); card.className = "rowcard " + (tr.className || "");
        var t = document.createElement("div"); t.className = "rc-t"; t.innerHTML = tds[0].innerHTML; card.appendChild(t);
        var col = +(tds[0].getAttribute("colspan") || 1), money = document.createElement("div"), rows = document.createElement("div"), acts = document.createElement("div");
        money.className = "mgrid"; rows.className = "rc-rows"; acts.className = "rc-acts";
        tds.slice(1).forEach(function (td) {
          var label = heads[col] || ""; col += +(td.getAttribute("colspan") || 1);
          var txt = td.textContent.trim(), links = $$("a", td);
          if (!txt || /^[-–—]$/.test(txt)) return;
          if (links.length && links[0].textContent.trim() === txt) { links.forEach(function (a) { a.classList.add("bp-btn"); acts.appendChild(a); }); return; }
          var f = document.createElement("div");
          if (td.classList.contains("num") || /^[\u2212-]?\u20b9/.test(txt)) { f.className = "mf"; f.innerHTML = '<span class="k">' + esc(label) + '</span><span class="v">' + td.innerHTML + "</span>"; money.appendChild(f); }
          else { f.className = "rc-f"; f.innerHTML = (label ? '<span class="k">' + esc(label) + "</span>" : "") + '<span class="v">' + td.innerHTML + "</span>"; rows.appendChild(f); }
        });
        if (money.children.length) { money.classList.add("m" + Math.min(money.children.length, 4)); card.appendChild(money); }
        if (rows.children.length) card.appendChild(rows);
        if (acts.children.length) card.appendChild(acts);
        wrap.appendChild(card);
      });
      var holder = tbl.parentNode; if (holder.classList && holder.classList.contains("table-scroll")) { holder.parentNode.replaceChild(wrap, holder); } else { holder.replaceChild(wrap, tbl); }
    };
    var cur = "";
    var unlock = async function (pin, keep) {
      var html = new TextDecoder().decode(await dec(b64(DATA), pin));
      var v = $("#vault"); v.innerHTML = html; v.hidden = false; $("#lock").hidden = true; cur = pin;
      $$("img[data-logo]", v).forEach(function (i) { i.src = LOGO; });
      $$("table", v).forEach(function (t) { try { cardify(t); } catch (e) {} });
      $$("a[href]", v).forEach(function (a) { if (/^\/plans\//.test(a.getAttribute("href"))) { var pp = a.closest("p") || a; pp.hidden = true; } });
      $$("a[href]", v).forEach(function (a) { var h = a.getAttribute("href"); if (/^\/assets\//.test(h)) a.setAttribute("href", ".." + h); });
      $$("img", v).forEach(function (i) { var s = i.getAttribute("src"); if (/^\/assets\//.test(s)) i.setAttribute("src", ".." + s); });
      try { sessionStorage.setItem("bk", pin); if (keep) localStorage.setItem("sl-bk", JSON.stringify({p: pin, t: Date.now() + 400 * 864e5})); } catch (e) {}
      if (window.L === undefined && navigator.onLine && $("#fl-map")) {
        var l = document.createElement("link"); l.rel = "stylesheet"; l.href = "https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css"; l.integrity = "sha384-c6Rcwz4e4CITMbu/NBmnNS8yN2sC3cUElMEMfP3vqqKFp7GOYaaBBCqmaWBjmkjb"; l.crossOrigin = "anonymous"; document.head.appendChild(l);
        var s = document.createElement("script"); s.src = "https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"; s.integrity = "sha384-NElt3Op+9NBMCYaef5HxeJmU4Xeard/Lku8ek6hoPTvYkQPh3zLIrJP7KiRocsxO"; s.crossOrigin = "anonymous"; s.onload = function () { try { initFlightMap(); } catch (e) {} }; document.head.appendChild(s);
      } else { try { initFlightMap(); } catch (e) {} }
      $$("a.enc-link", v).forEach(function (a) {
        a.addEventListener("click", async function (e) {
          e.preventDefault();
          var old = a.textContent; a.textContent = "Opening...";
          try {
            var r = await fetch(BASE + a.getAttribute("data-enc") + ".enc");
            var pdf = await dec(new Uint8Array(await r.arrayBuffer()), cur);
            openPdf(pdf, a.textContent.trim() || "Ticket");
          } catch (err) { alert("Could not open the file. Open it once with signal, then it works offline."); }
          a.textContent = old;
        });
      });
      var lk = document.createElement("p"); lk.className = "muted"; lk.innerHTML = '<a href="#" id="relock">Lock this page</a>'; v.appendChild(lk);
      $("#relock").addEventListener("click", function (e) { e.preventDefault(); try { sessionStorage.removeItem("bk"); localStorage.removeItem("sl-bk"); } catch (x) {} location.reload(); });
    };
    $("#lockform").addEventListener("submit", async function (e) {
      e.preventDefault(); var err = $("#lockerr"); err.textContent = "Unlocking..."; err.className = "muted";
      try { await unlock($("#pin").value, $("#remember").checked); err.textContent = ""; } catch (x) { err.className = "err"; err.textContent = "Wrong password."; }
    });
    try { var kept = null; try { kept = JSON.parse(localStorage.getItem("sl-bk")); } catch (x) {} if (kept && kept.t < Date.now()) { localStorage.removeItem("sl-bk"); kept = null; } var sp = sessionStorage.getItem("bk") || (kept && kept.p); if (sp) unlock(sp, !!kept).catch(function () {}); } catch (e) {}
  }

  /* ---- offline saving */
  var btn = $("#offline"), btn2 = $("#offline-pdf"), msg = $("#offmsg");
  if (btn && window.caches) {
    var run = function (key, label, button) {
      button.disabled = true; msg.textContent = "Saving...";
      fetch("precache.json", { cache: "reload" }).then(function (r) { return r.json(); }).then(function (j) {
        var list = key === "pdfs" ? j.pdfs : j.images.concat(j.docs);
        return caches.open("sl-m-img").then(function (c) {
          var done = 0, ok = 0, i = 0, total = list.length;
          function next() {
            if (i >= total) { msg.textContent = "Saved " + ok + " of " + total + " " + label + ". You can go offline."; button.disabled = false; return; }
            var u = list[i++];
            return c.match(u).then(function (hit) { return hit ? (ok++, 0) : c.add(u).then(function () { ok++; }).catch(function () {}); }).then(function () { done++; msg.textContent = "Saving " + done + " of " + total; return next(); });
          }
          return next();
        });
      }).catch(function () { msg.textContent = "Could not save. Try again on Wi-Fi."; button.disabled = false; });
    };
    btn.addEventListener("click", function () { run("img", "files", btn); });
    if (btn2) btn2.addEventListener("click", function () { run("pdfs", "PDFs", btn2); });
  } else if (btn) { btn.hidden = true; if (btn2) btn2.hidden = true; }

  function openAcc() { var id = decodeURIComponent((location.hash || "").slice(1)); var d = id && document.getElementById(id); if (d && d.tagName === "DETAILS") { d.open = true; setTimeout(function () { d.scrollIntoView(); }, 50); } }
  window.addEventListener("hashchange", openAcc); openAcc(); annotate($("main"));

  if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(function () {});
})();
