#!/usr/bin/env python3
"""Build the separate iPhone version of the Sri Lanka plan into /m/.

Reads the desktop pages (plans/sri-lanka*.html) and writes plain static pages.
The desktop files are never changed and nothing on the desktop site links here.
Run:  python3 tools/build_mobile.py
"""
import re, json, hashlib, datetime
from pathlib import Path
from lxml import html as LH

ROOT = Path(__file__).resolve().parent.parent
PLANS = ROOT / "plans"
OUT = ROOT / "m"
OUT.mkdir(exist_ok=True)
START = datetime.date(2027, 3, 13)
IMAGES = set()


# ---------------------------------------------------------------- helpers
def read(name):
    s = (PLANS / name).read_text(encoding="utf-8")
    s = re.sub(r"\{\{\s*'([^']+)'\s*\|\s*relative_url\s*\}\}", r"\1", s)
    s = re.sub(r"\{%.*?%\}", "", s)
    return s


def section(raw, sid):
    m = re.search(r'<section id="%s"[^>]*>(.*?)</section>' % re.escape(sid), raw, re.S)
    return m.group(1) if m else ""


def all_sections(raw):
    return re.findall(r'<section id="([^"]+)"[^>]*>(.*?)</section>', raw, re.S)


def inner(el):
    s = (el.text or "")
    for c in el:
        s += LH.tostring(c, encoding="unicode")
    return s


def frag(s):
    return LH.fragment_fromstring("<div>%s</div>" % s)


def unwrap(a):
    parent = a.getparent()
    if parent is None:
        return
    prev = a.getprevious()
    txt = a.text or ""
    for c in list(a):
        pass
    a.drop_tag()


def fix_path(p):
    """Map a desktop URL to the mobile tree. Returns None for desktop-only pages."""
    if p.startswith(("http://", "https://", "mailto:", "tel:")):
        return p
    if p.startswith("/assets/"):
        return ".." + p
    m = re.match(r"^/plans/sri-lanka/day-(\d)/?(#.*)?$", p)
    if m:
        return "day-%s.html" % m.group(1)
    if re.match(r"^/plans/sri-lanka/restaurants/?", p):
        return "eat.html"
    if re.match(r"^/plans/sri-lanka/?$", p):
        return "more.html"
    return None


def clean(el, keep_h2=False):
    """Make a fragment safe and local: no svg, desktop links unwrapped, paths fixed."""
    for bad in el.xpath(".//svg | .//script | .//style | .//button | .//template | .//iframe"):
        bad.drop_tree()
    for a in el.xpath(".//a[@href]"):
        h = a.get("href")
        if h.startswith("#"):
            a.drop_tag()
            continue
        n = fix_path(h)
        if n is None:
            a.drop_tag()
        else:
            a.set("href", n)
            if n.startswith("http"):
                a.set("target", "_blank"); a.set("rel", "noopener")
    for img in el.xpath(".//img"):
        src = img.get("src") or ""
        n = fix_path(src)
        if n is None:
            img.drop_tree(); continue
        img.set("src", n); img.set("loading", "lazy")
        for k in ("width", "height"):
            if k in img.attrib: del img.attrib[k]
        IMAGES.add(n.split("?")[0])
    if not keep_h2:
        for h in el.xpath("./h2"):
            h.drop_tree()
    return el


def cards_from_tables(el):
    """Turn every table into stacked cards that read well on a phone."""
    for tbl in el.xpath(".//table"):
        heads = [re.sub(r"\s+", " ", "".join(th.itertext())).strip() for th in tbl.xpath(".//thead//th")]
        wrap = LH.fragment_fromstring('<div class="cards"></div>')
        for tr in tbl.xpath(".//tbody/tr"):
            tds = tr.xpath("./td")
            if not tds:
                continue
            card = LH.fragment_fromstring('<div class="rowcard"></div>')
            t = LH.fragment_fromstring('<div class="rc-t"></div>')
            t.text = tds[0].text
            for c in tds[0]:
                t.append(c)
            card.append(t)
            for i, td in enumerate(tds[1:], 1):
                txt = "".join(td.itertext()).strip()
                if not txt or txt in ("-", "–", "—"):
                    continue
                f = LH.fragment_fromstring('<div class="rc-f"></div>')
                k = LH.fragment_fromstring('<span class="k"></span>')
                k.text = heads[i] if i < len(heads) else ""
                v = LH.fragment_fromstring('<span class="v"></span>')
                v.text = td.text
                for c in td:
                    v.append(c)
                f.append(k); f.append(v)
                card.append(f)
            wrap.append(card)
        holder = tbl.getparent()
        if holder is not None and "table-scroll" in (holder.get("class") or ""):
            tbl = holder
        tbl.getparent().replace(tbl, wrap)
    return el


def tidy(html_str, keep_h2=False):
    el = frag(html_str)
    clean(el, keep_h2)
    cards_from_tables(el)
    for node in el.iter():
        if node.tag in ("table", "div", "span", "p", "ul", "li", "h3", "h4", "strong", "a", "img", "figure", "figcaption", "article", "header", "ol", "details", "summary", "dl", "dt", "dd", "small", "b", "em", "i", "br", "button", "section", "nav"):
            pass
    return inner(el)


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def text(el):
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip()


# ---------------------------------------------------------------- shell
NAV = [("index.html", "Home", '<path d="M3 11l9-8 9 8M5 10v10h5v-6h4v6h5V10"/>'),
       ("eat.html", "Eat", '<path d="M7 3v8M4 3v5a3 3 0 0 0 6 0V3M7 11v10M17 3c-2 2-3 5-3 8h3v10"/>'),
       ("more.html", "Info", '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/>')]


def shell(title, body, active, day_nav=None, desc=""):
    tabs = "".join(
        '<a href="%s"%s><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><span>%s</span></a>'
        % (h, ' aria-current="page"' if h == active else "", ic, lbl) for h, lbl, ic in NAV)
    chips = ""
    if day_nav:
        chips = '<nav class="chips" aria-label="Days">' + "".join(
            '<a href="day-%d.html"%s>%d</a>' % (d, ' aria-current="page"' if d == day_nav else "", d) for d in range(1, 10)) + "</nav>"
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>%(title)s</title>
<meta name="robots" content="noindex,nofollow,noarchive">
<meta name="description" content="%(desc)s">
<meta name="theme-color" content="#F2EAD8">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="Sri Lanka">
<meta name="format-detection" content="telephone=no">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="icon" href="icon-192.png">
<link rel="stylesheet" href="app.css">
</head>
<body>
<div class="deskblock" hidden>
<div><h1>This is the phone version</h1>
<p>Open this link on your iPhone. On a computer, use the full site.</p>
<p><a class="btn" href="../plans/sri-lanka/">Open the full site</a></p>
<p><button type="button" id="preview">Preview here anyway</button></p></div>
</div>
<div class="app">
%(chips)s
<main>
%(body)s
</main>
</div>
<nav class="tabs" aria-label="Main">%(tabs)s</nav>
<script src="app.js"></script>
</body>
</html>
""" % dict(title=esc(title), desc=esc(desc), body=body, tabs=tabs, chips=chips)


# ---------------------------------------------------------------- day pages
DAYS = []


def parse_day(n):
    raw = read("sri-lanka-day-%d.html" % n)
    lede = re.search(r'<p class="lede">(.*?)</p>', raw, re.S).group(1)
    meta = re.search(r'<p class="hero-meta">(.*?)</p>', raw, re.S)
    stops = [re.sub(r"<[^>]+>", "", x) for x in re.findall(r'<span class="hr-stop">(.*?)</span>', raw)]
    stops = [re.sub(r"^\d+", "", s) for s in stops]
    date = START + datetime.timedelta(days=n - 1)
    lede_txt = re.sub(r"<[^>]+>", "", lede)
    short = lede_txt.split(". ", 1)[1] if ". " in lede_txt else lede_txt
    return raw, dict(n=n, date=date, lede=lede_txt, short=short, stops=stops, meta=re.sub(r"<[^>]+>", "", meta.group(1)) if meta else "")


def build_day(n):
    raw, info = parse_day(n)
    DAYS.append(info)
    parts = []
    # hero
    route = ' <span class="ar">to</span> '.join(esc(s) for s in info["stops"])
    parts.append('<header class="hero"><p class="kick">Day %d · %s</p><h1>%s</h1><p class="route">%s</p><p class="muted">%s</p></header>'
                 % (n, info["date"].strftime("%a %d %b"), esc(info["short"]), route, esc(info["meta"])))
    # posters
    posters = re.findall(r'<figure class="trip-logo"><img src="([^"]+)" alt="([^"]*)"', raw)
    if posters:
        figs = ""
        for src, alt in posters:
            p = fix_path(src.split("?")[0]) + ("?" + src.split("?")[1] if "?" in src else "")
            IMAGES.add(p.split("?")[0])
            figs += '<a href="%s" target="_blank" rel="noopener"><img src="%s" alt="%s" loading="lazy"></a>' % (p, p, alt)
        parts.append('<div class="posters">%s</div>' % figs)
    # weather
    w = re.search(r'<p class="day-weather">(.*?)</p>', raw, re.S)
    if w:
        parts.append('<p class="weather">%s</p>' % tidy('<p>' + w.group(1) + '</p>').replace("<p>", "").replace("</p>", ""))
    # timeline
    tl = ""
    for sid, body in all_sections(raw):
        if sid != "times":
            continue
        t = frag(body)
        heads = [text(h).lower() for h in t.xpath(".//table[contains(@class,'tl-times')]//th")]
        rows = []
        for tr in t.xpath(".//table[contains(@class,'tl-times')]//tbody/tr"):
            tds = tr.xpath("./td")
            if len(tds) < 2:
                continue
            clean(tr)
            def cell(i):
                return inner(tds[i]) if i < len(tds) else ""
            rows.append((cell(0), cell(1), cell(2) if len(tds) > 2 else "", cell(3) if len(tds) > 3 else ""))
        if rows:
            tl = '<ol class="timeline">' + "".join(
                '<li><div class="tm">%s</div><div class="tb"><h3>%s</h3>%s%s</div></li>' % (
                    a, b, ('<p class="du">%s</p>' % c) if text(frag(c)) else "", ('<p class="nt">%s</p>' % d) if text(frag(d)) else "")
                for a, b, c, d in rows) + "</ol>"
    parts.append('<section><h2>The day</h2>%s</section>' % tl)
    # about
    a = re.search(r'<div class="about-text">(.*?)</div>', raw, re.S)
    if a:
        parts.append('<section><h2>About</h2>%s</section>' % tidy(a.group(1)))
    # map
    mp = re.search(r'<div class="day-maps">(.*?)</div>', raw, re.S)
    if mp:
        img = re.search(r'<img src="([^"]+)"', mp.group(1))
        mimg = fix_path(img.group(1)); IMAGES.add(mimg)
        key = re.search(r'<ul class="mkey">(.*?)</ul>', section(raw, "map"), re.S)
        small = re.search(r'<p class="small">(.*?)</p>', section(raw, "map"), re.S)
        parts.append('<section><h2>Map</h2><a class="map" href="%s" target="_blank" rel="noopener"><img src="%s" alt="Map of day %d" loading="lazy"></a><p class="muted">Tap the map for the full size, then pinch to zoom.</p>%s%s</section>'
                     % (mimg, mimg, n, ('<p class="muted">%s</p>' % tidy('<p>' + small.group(1) + '</p>').replace("<p>", "").replace("</p>", "")) if small else "",
                        ('<details class="key"><summary>Map key</summary><ul>%s</ul></details>' % tidy('<ul>' + key.group(1) + '</ul>').replace("<ul>", "").replace("</ul>", "")) if key else ""))
    # places, tickets, eat and any other sections
    skip = {"glance", "times", "about", "map", "credits", "sigiriya-3d"}
    titles = {"places": "The places", "tickets": "Entry charges and tickets", "eat": "Where we eat"}
    for sid, body in all_sections(raw):
        if sid in skip:
            continue
        h2 = re.search(r"<h2[^>]*>(.*?)</h2>", body, re.S)
        title = re.sub(r"<[^>]+>", "", h2.group(1)).strip() if h2 else titles.get(sid, sid)
        parts.append('<section id="%s"><h2>%s</h2>%s</section>' % (sid, esc(title), tidy(body)))
    # credits
    cr = section(raw, "credits")
    if cr:
        parts.append('<details class="credits"><summary>Photo credits</summary>%s</details>' % tidy(cr))
    # prev / next
    pn = '<nav class="pn">'
    pn += ('<a href="day-%d.html">&larr; Day %d</a>' % (n - 1, n - 1)) if n > 1 else "<span></span>"
    pn += ('<a href="day-%d.html">Day %d &rarr;</a>' % (n + 1, n + 1)) if n < 9 else "<span></span>"
    pn += "</nav>"
    parts.append(pn)
    (OUT / ("day-%d.html" % n)).write_text(
        shell("Day %d · %s" % (n, info["short"]), "\n".join(parts), "index.html", day_nav=n, desc=info["lede"]), encoding="utf-8")


# ---------------------------------------------------------------- eat page
def build_eat():
    raw = read("sri-lanka-restaurants.html")
    templates = dict(re.findall(r'<template id="([^"]+)">(.*?)</template>', raw, re.S))
    cities = re.findall(r'<section id="([^"]+)" class="cb-city">\s*<h2>(.*?)</h2>(.*?)</section>', raw, re.S)
    chips = '<nav class="jump">' + "".join('<a href="#%s">%s</a>' % (cid, esc(t.title())) for cid, t, _ in cities) + "</nav>"
    body = ['<header class="hero"><p class="kick">Sri Lanka 2027</p><h1>Where we eat</h1><p class="muted">We are all vegetarian. Prices are in LKR with INR, at 1 INR = 3.56 LKR. Tap Menu on a card for the full menu.</p></header>', chips]
    for cid, title, inner_html in cities:
        cards = []
        for m in re.finditer(r'<article class="rc"[^>]*>.*?</article>', inner_html, re.S):
            card = m.group(0)
            btn = re.search(r'data-menu="([^"]+)"', card)
            menu = templates.get(btn.group(1)) if btn else None
            card = re.sub(r"<button.*?</button>", "", card, flags=re.S)
            card = re.sub(r'<div class="rc-actions">(.*?)</div>', lambda mm: '<div class="rc-actions">%s</div>' % mm.group(1), card, flags=re.S)
            tid = re.search(r'id="([^"]+)"', card).group(1)
            h = tidy(card)
            if menu:
                h = h.replace('</article>', '')
                h = re.sub(r"</div>\s*$", "", h) if False else h
                h += '<details class="menu"><summary>Menu</summary>%s</details>' % tidy(menu, keep_h2=True)
            cards.append('<article class="rest" id="%s">%s</article>' % (tid, re.sub(r"^<article[^>]*>|</article>$", "", h.strip())))
        body.append('<section id="%s"><h2>%s</h2>%s</section>' % (cid, esc(title.title()), "".join(cards)))
    (OUT / "eat.html").write_text(shell("Where we eat · Sri Lanka", "\n".join(body), "eat.html", desc="Restaurants and menus"), encoding="utf-8")


# ---------------------------------------------------------------- info page
def build_more():
    raw = read("sri-lanka.html")
    body = ['<header class="hero"><p class="kick">Sri Lanka 2027</p><h1>Info</h1><p class="muted">Budget, entry prices, tips and backup plans.</p></header>']
    for sid, ttl in (("tips", "Travel tips"), ("budget", "Budget"), ("saarc", "SAARC entry prices"), ("backup", "Backup plans")):
        body.append('<section id="%s"><h2>%s</h2>%s</section>' % (sid, ttl, tidy(section(raw, sid))))
    (OUT / "more.html").write_text(shell("Info · Sri Lanka 2027", "\n".join(body), "more.html", desc="Budget, tips and backup plans"), encoding="utf-8")


# ---------------------------------------------------------------- home
GUIDES = [("sri-lanka-travel-guide.pdf", "Travel guide", "The whole trip, printable"),
          ("sri-lanka-sigiriya-guide.pdf", "Sigiriya guide book", "For the climb"),
          ("sri-lanka-dambulla-guide.pdf", "Dambulla guide", "Cave temple"),
          ("sri-lanka-kandy-map.pdf", "Kandy map", "Days 3 and 4"),
          ("sri-lanka-nuwara-eliya-guide.pdf", "Nuwara Eliya guide", "Day 4"),
          ("sri-lanka-yala-guide.pdf", "Yala guide", "Safari"),
          ("sri-lanka-galle-guide.pdf", "Galle guide", "Day 9"),
          ("sri-lanka-colombo-cycle-map.pdf", "Colombo cycle map", "Day 1 and 2"),
          ("sri-lanka-places.pdf", "Places list", "One page"),
          ("sri-lanka-booking-checklist.pdf", "Booking checklist", "What to book")]


def build_home():
    cards = ""
    for d in sorted(DAYS, key=lambda x: x["n"]):
        cards += ('<a class="day" href="day-%d.html" data-day="%d" data-date="%s"><b>%d</b><span><strong>%s</strong><small>%s · %s</small></span></a>'
                  % (d["n"], d["n"], d["date"].isoformat(), d["n"], esc(d["short"]), d["date"].strftime("%a %d %b"), esc(d["meta"])))
    guides = "".join('<a class="guide" href="../assets/plans/%s" target="_blank" rel="noopener"><strong>%s</strong><small>%s</small></a>' % (f, t, s) for f, t, s in GUIDES)
    body = """<header class="hero home"><p class="kick">13 to 21 March 2027</p><h1>Sri Lanka</h1><p class="muted">Aditya, Rishikesh and Shashank. Nine days by bus, train and tuk-tuk.</p>
<div id="today" class="today" hidden></div></header>
<section><h2>The 9 days</h2><div class="days">%s</div></section>
<section><h2>Guides to download</h2><div class="guides">%s</div></section>
<section><h2>Offline</h2><p class="muted">Save the photos and maps now, on Wi-Fi, so everything works without signal.</p><button class="btn" id="offline" type="button">Save for offline</button><p class="muted" id="offmsg"></p></section>
""" % (cards, guides)
    (OUT / "index.html").write_text(shell("Sri Lanka 2027", body, "index.html", desc="Sri Lanka 13 to 21 March 2027"), encoding="utf-8")


# ---------------------------------------------------------------- run
for n in range(1, 10):
    build_day(n)
build_eat()
build_more()
build_home()

files = sorted(p.name for p in OUT.glob("*.html"))
version = hashlib.sha1("".join((OUT / f).read_text() for f in files).encode()).hexdigest()[:10]
(OUT / "precache.json").write_text(json.dumps({"version": version, "pages": files, "images": sorted(IMAGES)}, indent=0))
print("built", len(files), "pages,", len(IMAGES), "images, version", version)

sw = """/* generated by tools/build_mobile.py */
const V = 'sl-m-%s', IMG = 'sl-m-img';
const CORE = ['./', 'app.css', 'app.js', 'manifest.webmanifest', 'icon-180.png', 'icon-192.png', 'icon-512.png'].concat(%s);
self.addEventListener('install', e => { e.waitUntil(caches.open(V).then(c => c.addAll(CORE)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V && k !== IMG).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const r = e.request; if (r.method !== 'GET') return;
  const u = new URL(r.url); if (u.origin !== location.origin) return;
  const base = new URL('./', location).pathname;
  const local = u.pathname.startsWith(base);
  if (local && (r.mode === 'navigate' || /\\.(html|css|js|json|webmanifest)$/.test(u.pathname) || u.pathname.endsWith('/'))) {
    e.respondWith(caches.open(V).then(c => c.match(r, {ignoreSearch: true}).then(hit => {
      const net = fetch(r).then(res => { if (res.ok) c.put(r, res.clone()); return res; }).catch(() => hit);
      return hit || net;
    })));
    return;
  }
  e.respondWith(caches.match(r, {ignoreSearch: true}).then(hit => hit || fetch(r).then(res => { if (res.ok) { const cp = res.clone(); caches.open(IMG).then(c => c.put(r, cp)); } return res; })));
});
""" % (version, json.dumps(files))
(OUT / "sw.js").write_text(sw)
