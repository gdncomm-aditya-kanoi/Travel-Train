#!/usr/bin/env python3
"""Build the separate iPhone app version of the Sri Lanka plan into /m/.

Reads the desktop pages (plans/sri-lanka*.html, _data/*.json) and writes plain static pages
in the same look as the Restaurants, Drone and Routes pages. The desktop files are never changed
and nothing on the desktop site links here.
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
ROUTES = json.loads((ROOT / "_data" / "routes.json").read_text(encoding="utf-8"))
REMINDERS = json.loads((ROOT / "_data" / "reminders.json").read_text(encoding="utf-8"))
RATES_FALLBACK = {"USD": 1, "INR": 92.08, "LKR": 333.21, "asof": "16 Dec 2026"}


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


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(el):
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip()


def fix_path(p):
    """Map a desktop URL to the mobile tree. Returns None for desktop-only pages."""
    if p.startswith(("http://", "https://", "mailto:", "tel:")):
        return p
    if p.startswith("/assets/"):
        return ".." + p
    m = re.match(r"^/plans/sri-lanka/day-(\d)/?(#.*)?$", p)
    if m:
        return "day-%s.html%s" % (m.group(1), m.group(2) or "")
    m = re.match(r"^/plans/sri-lanka/restaurants/?(#.*)?$", p)
    if m:
        return "eat.html%s" % (m.group(1) or "")
    for page, out in (("activities", "activities.html"), ("drone", "drone.html"), ("reminders", "reminders.html"), ("scams", "scams.html"),
                      ("routes", "routes.html"), ("bookings", "wallet.html#tickets")):
        if re.match(r"^/plans/sri-lanka/%s/?$" % page, p):
            return out
    if re.match(r"^/plans/sri-lanka/?$", p):
        return "info.html"
    return None


THREED = {"sigiriya-3d": ("sg3d", "Sigiriya, pulled apart"), "kandy-3d": ("sg3d kd3d", "Sri Dalada Maligawa, in 3D"), "galle-3d": ("sg3d kd3d gl3d", "Galle Fort, in 3D")}
MODEL_FILES = {"sri-dalada-maligawa.glb": "models/sri-dalada-maligawa.glb", "galle-fort-real-3d.glb": "models/galle-fort-real-3d.glb"}
THREED_ASSETS = ["lib/three.min.js", "lib/model-viewer.min.js", "sigiriya3d.js", "galle3d.js"] + sorted(MODEL_FILES.values())


def threed_section(raw, sid):
    """Offline copy of a 3D section: local libraries and models, no sprite icons, no CDN links."""
    inner_html = section(raw, sid)
    if not inner_html:
        return ""
    inner_html = re.sub(r"<link[^>]*>|<script[^>]*src=[^>]*></script>|<svg.*?</svg>", "", inner_html, flags=re.S)
    inner_html = re.sub(r'/assets/(sri-dalada-maligawa\.glb|galle-fort-real-3d\.glb)', lambda m: "models/" + m.group(1), inner_html)
    if "kandy-3d-banner.jpg" in inner_html:
        inner_html = inner_html.replace('src="/assets/images/sri-lanka/kandy-3d-banner.jpg"', 'src="../assets/images/sri-lanka/kandy-3d-banner.jpg"')
        IMAGES.add("../assets/images/sri-lanka/kandy-3d-banner.jpg")
    cls, _ = THREED[sid]
    attr = ' data-img="../assets/images/sri-lanka/"' if sid == "sigiriya-3d" else ""
    if sid == "sigiriya-3d":
        for im in re.findall(r'img: "([^"]+)"', (ROOT / "assets" / "js" / "sigiriya3d.js").read_text(encoding="utf-8")):
            IMAGES.add("../assets/images/sri-lanka/" + im)
        tail = '<script src="lib/three.min.js"></script><script src="sigiriya3d.js"></script>'
    elif sid == "galle-3d":
        tail = '<script type="module" src="lib/model-viewer.min.js"></script><script src="galle3d.js"></script>'
    else:
        tail = '<script type="module" src="lib/model-viewer.min.js"></script>'
    return '<section id="%s" class="%s"%s>%s%s</section>' % (sid, cls, attr, inner_html, tail)



def clean(el, keep_h2=False):
    """Make a fragment safe and local: no scripts/buttons, desktop links fixed, paths fixed."""
    for bad in el.xpath(".//svg[not(ancestor::span[contains(@class,'rc-tag')])] | .//script | .//style | .//button | .//template | .//iframe | .//form"):
        bad.drop_tree()
    for a in el.xpath(".//a[@href]"):
        h = a.get("href")
        if h.startswith("#"):
            continue
        n = fix_path(h)
        if n is None:
            a.drop_tag()
        else:
            a.set("href", n)
            if n.startswith("http") or n.endswith(".pdf") or n.endswith(".ics"):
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
        heads = [text(th) for th in tbl.xpath(".//thead//th")]
        wrap = LH.fragment_fromstring('<div class="cards"></div>')
        for tr in tbl.xpath(".//tbody/tr"):
            tds = tr.xpath("./td")
            if not tds:
                continue
            if "band" in (tr.get("class") or "") or len(tds) == 1:
                bh = LH.fragment_fromstring('<h4 class="bandh"></h4>')
                bh.text = text(tds[0])
                wrap.append(bh)
                continue
            card = LH.fragment_fromstring('<div class="rowcard"></div>')
            if tr.get("class"):
                card.set("class", "rowcard " + tr.get("class"))
            t = LH.fragment_fromstring('<div class="rc-t"></div>')
            t.text = tds[0].text
            for c in tds[0]:
                t.append(c)
            card.append(t)
            for i, td in enumerate(tds[1:], 1):
                txt = "".join(td.itertext()).strip()
                has_inp = bool(td.xpath(".//input"))
                if (not txt and not has_inp) or txt in ("-", "–", "—"):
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
    return inner(el)


def maps_q(q):
    return "https://www.google.com/maps/search/?api=1&query=" + q.replace(" ", "+")


# ---------------------------------------------------------------- shell
ICONS = {
    "today": '<path d="M3 11l9-8 9 8M5 10v10h5v-6h4v6h5V10"/>',
    "days": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "eat": '<path d="M7 3v8M4 3v5a3 3 0 0 0 6 0V3M7 11v10M17 3c-2 2-3 5-3 8h3v10"/>',
    "wallet": '<rect x="3" y="6" width="18" height="14" rx="2"/><path d="M3 10h18M16 15h2"/>',
    "more": '<circle cx="5" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="19" cy="12" r="1.6"/>',
}
TABS = [("index.html", "Today", "today"), ("days.html", "Days", "days"), ("eat.html", "Eat", "eat"),
        ("wallet.html", "Wallet", "wallet"), ("more.html", "More", "more")]


def shell(title, body, tab, desc="", back=None, extra_head="", bodycls=""):
    tabs = "".join('<a href="%s"%s><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><span>%s</span></a>'
                   % (h, ' aria-current="page"' if h == tab else "", ICONS[ic], lbl) for h, lbl, ic in TABS)
    topbar = ""
    if back:
        topbar = '<a class="back" href="%s"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>%s</a>' % back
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
%(extra_head)s</head>
<body class="%(bodycls)s">
<div class="deskblock" hidden>
<div><h1>This is the phone version</h1>
<p>Open this link on your iPhone. On a computer, use the full site.</p>
<p><a class="btn" href="../plans/sri-lanka/">Open the full site</a></p>
<p><button type="button" id="preview" class="btn ghost">Preview here anyway</button></p></div>
</div>
<div class="app">
%(topbar)s
<main>
%(body)s
</main>
</div>
<nav class="tabs" aria-label="Main">%(tabs)s</nav>
<script src="app.js"></script>
</body>
</html>
""" % dict(title=esc(title), desc=esc(desc), body=body, tabs=tabs, topbar=topbar, extra_head=extra_head, bodycls=bodycls)


def hero(kick, title, sub="", extra=""):
    return ('<header class="hero"><p class="kick">%s</p><h1>%s</h1>%s%s</header>'
            % (kick, title, ('<p class="sub">%s</p>' % sub) if sub else "", extra))


def jump(items):
    return '<nav class="jump%s" aria-label="Sections">' % (" fit" if len(items) <= 6 else "") + "" + "".join('<a href="#%s">%s</a>' % (i, esc(t)) for i, t in items) + "</nav>"


# ---------------------------------------------------------------- day pages
DAYS = []
LEG = {"train": "Train", "tuk": "Tuk-tuk", "walk": "Walk", "cab": "Cab", "bus": "Bus", "start": "Start"}


def day_route(n):
    return ROUTES["days"][n - 1]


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
    r = day_route(n)
    parts = []
    route = ' <span class="ar">&rarr;</span> '.join(esc(s) for s in info["stops"])
    parts.append(hero("Day %d of 9 · %s" % (n, info["date"].strftime("%a %d %b")), esc(info["short"]), route,
                      ('<p class="meta">%s</p>' % esc(info["meta"])) if info["meta"] else ""))
    parts.append('<div class="actions"><a class="act primary" href="%s" target="_blank" rel="noopener">Open live route</a>'
                 '<a class="act" href="routes.html#day-%d">Stops and times</a><a class="act" href="#eat">Where we eat</a></div>' % (esc(r["gmaps"]), n))
    posters = re.findall(r'<figure class="trip-logo"><img src="([^"]+)" alt="([^"]*)"', raw)
    if posters:
        figs = ""
        for src, alt in posters:
            p = fix_path(src.split("?")[0]) + ("?" + src.split("?")[1] if "?" in src else "")
            IMAGES.add(p.split("?")[0])
            figs += '<a href="%s" target="_blank" rel="noopener"><img src="%s" alt="%s" loading="lazy"></a>' % (p, p, alt)
        parts.append('<div class="posters%s">%s</div>' % (" one" if len(posters) == 1 else "", figs))
    w = re.search(r'<p class="day-weather">(.*?)</p>', raw, re.S)
    if w:
        parts.append('<p class="weather">%s</p>' % tidy('<p>' + w.group(1) + '</p>').replace("<p>", "").replace("</p>", ""))
    tl = ""
    for sid, body in all_sections(raw):
        if sid != "times":
            continue
        t = frag(body)
        rows = []
        for tr in t.xpath(".//table[contains(@class,'tl-times')]//tbody/tr"):
            tds = tr.xpath("./td")
            if len(tds) < 2:
                continue
            clean(tr)
            cell = lambda i: inner(tds[i]) if i < len(tds) else ""
            rows.append((cell(0), cell(1), cell(2) if len(tds) > 2 else "", cell(3) if len(tds) > 3 else ""))
        if rows:
            tl = '<ol class="timeline">' + "".join(
                '<li><div class="tm">%s</div><div class="tb"><h3>%s</h3>%s%s</div></li>' % (
                    a, b, ('<p class="du">%s</p>' % c) if text(frag(c)) else "", ('<p class="nt">%s</p>' % d) if text(frag(d)) else "")
                for a, b, c, d in rows) + "</ol>"
    parts.append('<section id="plan"><h2>The day</h2>%s</section>' % tl)
    a = re.search(r'<div class="about-text">(.*?)</div>', raw, re.S)
    if a:
        parts.append('<details id="about" class="acc"><summary>About this day</summary><div class="acc-b">%s</div></details>' % tidy(a.group(1)))
    mp = re.search(r'<div class="day-maps">(.*?)</div>', raw, re.S)
    if mp:
        imgs = re.findall(r'<img src="([^"]+)"', mp.group(1))
        figs = ""
        for src in imgs:
            mimg = fix_path(src); IMAGES.add(mimg)
            figs += '<a class="map" href="%s" target="_blank" rel="noopener"><img src="%s" alt="Map of day %d" loading="lazy"></a>' % (mimg, mimg, n)
        key = re.search(r'<ul class="mkey">(.*?)</ul>', section(raw, "map"), re.S)
        small = re.search(r'<p class="small">(.*?)</p>', section(raw, "map"), re.S)
        parts.append('<section id="map"><h2>Map</h2>%s<p class="muted">Tap a map for the full size, then pinch to zoom.</p>%s%s</section>'
                     % (figs, ('<p class="muted">%s</p>' % tidy('<p>' + small.group(1) + '</p>').replace("<p>", "").replace("</p>", "")) if small else "",
                        ('<details class="key"><summary>Map key</summary><ul>%s</ul></details>' % tidy('<ul>' + key.group(1) + '</ul>').replace("<ul>", "").replace("</ul>", "")) if key else ""))
    skip = {"glance", "times", "about", "map", "credits", "sigiriya-3d", "kandy-3d", "galle-3d"}
    titles = {"places": "The places", "tickets": "Entry charges and tickets", "eat": "Where we eat", "nine-arch": "Nine Arch Bridge"}
    jumps = [("plan", "Plan")]
    if mp:
        jumps.append(("map", "Map"))
    for sid in ("sigiriya-3d", "kandy-3d", "galle-3d"):
        t3 = threed_section(raw, sid)
        if t3:
            parts.append(t3)
            jumps.append((sid, {"sigiriya-3d": "Sigiriya 3D", "kandy-3d": "Kandy 3D", "galle-3d": "Galle 3D"}[sid]))
    for sid, body in all_sections(raw):
        if sid in skip:
            continue
        h2 = re.search(r"<h2[^>]*>(.*?)</h2>", body, re.S)
        title = re.sub(r"<[^>]+>", "", h2.group(1)).strip() if h2 else titles.get(sid, sid)
        parts.append('<section id="%s"><h2>%s</h2>%s</section>' % (sid, esc(title), tidy(body)))
        jumps.append((sid, {"nine-arch": "Bridge", "tickets": "Tickets", "places": "Places", "eat": "Eat"}.get(sid, "Distances" if "far" in title.lower() else title.split(":")[0][:10])))
    cr = section(raw, "credits")
    if cr:
        parts.append('<details class="credits"><summary>Photo credits</summary>%s</details>' % tidy(cr))
    pn = '<nav class="pn">'
    pn += ('<a href="day-%d.html">&larr; Day %d</a>' % (n - 1, n - 1)) if n > 1 else "<span></span>"
    pn += ('<a href="day-%d.html">Day %d &rarr;</a>' % (n + 1, n + 1)) if n < 9 else "<span></span>"
    pn += "</nav>"
    parts.append(pn)
    parts.insert(1, '<nav class="dchips" aria-label="Days">' + "".join(
        '<a href="day-%d.html"%s>%d</a>' % (d, ' aria-current="page"' if d == n else "", d) for d in range(1, 10)) + "</nav>")
    parts.insert(2, jump(jumps))
    (OUT / ("day-%d.html" % n)).write_text(
        shell("Day %d · %s" % (n, info["short"]), "\n".join(parts), "days.html", desc=info["lede"], back=("days.html", "Days")), encoding="utf-8")


# ---------------------------------------------------------------- card pages (eat, activities, drone)
TEMPLATES = []


def card_html(card, templates):
    btn = re.search(r'data-menu="([^"]+)"', card)
    menu = templates.get(btn.group(1)) if btn else None
    card = re.sub(r"<button[^>]*data-menu=\"([^\"]+)\"[^>]*>.*?</button>", r'<a class="rc-menu" data-menu="\1" href="#menu">Menu</a>', card, flags=re.S)
    card = re.sub(r"<button.*?</button>", "", card, flags=re.S)
    tid = re.search(r'id="([^"]+)"', card)
    h = tidy(card)
    h = re.sub(r"^<article[^>]*>|</article>$", "", h.strip())
    if menu:
        TEMPLATES.append('<template id="%s">%s</template>' % (btn.group(1), tidy(menu, keep_h2=True)))
    return '<article class="rc"%s>%s</article>' % ((' id="%s"' % tid.group(1)) if tid else "", h)


def build_eat():
    raw = read("sri-lanka-restaurants.html")
    templates = dict(re.findall(r'<template id="([^"]+)">(.*?)</template>', raw, re.S))
    cities = re.findall(r'<section id="([^"]+)" class="cb-city">\s*<h2>(.*?)</h2>(.*?)</section>', raw, re.S)
    body = [hero("Sri Lanka 2027", "Where we eat", "We are all vegetarian. Prices in LKR with INR, at 1 INR = 3.56 LKR. Open the menu from a card."),
            '<div class="search"><input id="q" type="search" placeholder="Search a place, dish or town" aria-label="Search restaurants" autocomplete="off"><p class="muted" id="qn"></p></div>',
            jump([(c, t.title()) for c, t, _ in cities])]
    for cid, title, inner_html in cities:
        cards = "".join(card_html(m.group(0), templates) for m in re.finditer(r'<article class="rc"[^>]*>.*?</article>', inner_html, re.S))
        body.append('<section id="%s" class="city"><h2>%s</h2><div class="rc-list">%s</div></section>' % (cid, esc(title.title()), cards))
    body.append("".join(TEMPLATES)); TEMPLATES.clear()
    (OUT / "eat.html").write_text(shell("Where we eat · Sri Lanka", "\n".join(body), "eat.html", desc="Restaurants and menus", bodycls="searchable"), encoding="utf-8")


def build_activities():
    raw = read("sri-lanka-activities.html")
    secs = re.findall(r'<section id="([^"]+)" class="cb-city">\s*<h2>(.*?)</h2>(.*?)</section>', raw, re.S)
    lead = re.search(r"<header class=\"cb-head\">.*?<p>(.*?)</p>", raw, re.S)
    body = [hero("Sri Lanka 2027", "Activities", re.sub(r"<[^>]+>", "", lead.group(1)) if lead else ""),
            '<div class="search"><input id="q" type="search" placeholder="Search an activity" aria-label="Search activities" autocomplete="off"><p class="muted" id="qn"></p></div>',
            jump([(c, t.title()) for c, t, _ in secs])]
    for cid, title, inner_html in secs:
        cards = "".join(card_html(m.group(0), {}) for m in re.finditer(r'<article class="rc"[^>]*>.*?</article>', inner_html, re.S))
        body.append('<section id="%s" class="city"><h2>%s</h2><div class="rc-list">%s</div></section>' % (cid, esc(title.title()), cards))
    (OUT / "activities.html").write_text(shell("Activities · Sri Lanka", "\n".join(body), "more.html", desc="Things to do", back=("more.html", "More"), bodycls="searchable"), encoding="utf-8")


def build_drone():
    raw = read("sri-lanka-drone.html")
    secs = re.findall(r'<section id="([^"]+)" class="cb-city">\s*<h2>(.*?)</h2>(.*?)</section>', raw, re.S)
    rules = re.search(r'<div class="dr-rules">(.*?)</div>', raw, re.S)
    body = [hero("Sri Lanka 2027", "Drone checklist", "DJI Neo 2: the permission to ask for, what to pack and the rules for flying."),
            ('<div class="callout">%s</div>' % tidy(rules.group(1)).replace("<b>RULES FIRST</b>", '<b class="cl">RULES FIRST</b><br>')) if rules else "",
            jump([(c, re.sub(r"\s*\(\d+\)", "", t).title()) for c, t, _ in secs])]
    for cid, title, inner_html in secs:
        body.append('<section id="%s" class="city"><h2>%s</h2>%s</section>' % (cid, esc(title.title()), tidy(inner_html)))
    (OUT / "drone.html").write_text(shell("Drone checklist · Sri Lanka", "\n".join(body), "more.html", desc="Drone rules", back=("more.html", "More")), encoding="utf-8")


def build_scams():
    raw = read("sri-lanka-scams.html")
    secs = re.findall(r'<section id="([^"]+)" class="cb-city">\s*<h2>(.*?)</h2>(.*?)</section>', raw, re.S)
    rules = re.search(r'<div class="dr-rules">(.*?)</div>', raw, re.S)
    body = [hero("Sri Lanka 2027", "Scams to avoid", "Common hustles on our route, fair prices and how to break big notes."),
            ('<div class="callout">%s</div>' % tidy(rules.group(1)).replace("<b>ONE NUMBER TO SAVE</b>", '<b class="cl">ONE NUMBER TO SAVE</b><br>')) if rules else "",
            jump([(c, re.sub(r"\s*\(\d+\)", "", t).title()) for c, t, _ in secs]),
            '<p class="rk-legend"><span class="rc-tag t-vcommon">Very common</span> likely to meet <span class="rc-tag t-common">Common</span> reported often <span class="rc-tag t-rare">Rare</span> now and then</p>']
    for cid, title, inner_html in secs:
        body.append('<section id="%s" class="city"><h2>%s</h2>%s</section>' % (cid, esc(re.sub(r"\s*\(\d+\)", "", title).title()), tidy(inner_html)))
    (OUT / "scams.html").write_text(shell("Scams to avoid · Sri Lanka", "\n".join(body), "more.html", desc="Scams to avoid", back=("more.html", "More"), bodycls="scams"), encoding="utf-8")


# ---------------------------------------------------------------- info (overview sections)
def build_info():
    raw = read("sri-lanka.html")
    order = [("budget", "Budget"), ("stay", "Where to sleep"), ("to-book", "What to book"), ("book", "Where to book"), ("saarc", "SAARC prices"),
             ("tips", "Travel tips"), ("checks", "Check first"), ("backup", "Backup plans"), ("more", "More places"), ("maps", "Google Maps")]
    body = [hero("Sri Lanka 2027", "Plan info", "Tap a topic to open it.")]
    accs = ""
    for sid, ttl in order:
        s = section(raw, sid)
        if not s:
            continue
        accs += '<details id="%s" class="acc"><summary>%s</summary><div class="acc-b">%s</div></details>' % (sid, ttl, tidy(s))
    body.append('<div class="accs">%s</div>' % accs)
    (OUT / "info.html").write_text(shell("Plan info · Sri Lanka 2027", "\n".join(body), "more.html", desc="Budget, tips and backup plans", back=("more.html", "More"), bodycls="checks"), encoding="utf-8")


# ---------------------------------------------------------------- routes
def build_routes():
    days = ROUTES["days"]
    chips = '<nav class="dchips rchips" aria-label="Days">' + "".join(
        '<a href="#day-%d" data-d="%d">%d</a>' % (d["n"], d["n"], d["n"]) for d in days) + "</nav>"
    panels = ""
    for d in days:
        n = d["n"]
        stops = ""
        for s in d["stops"]:
            leg = LEG.get(s.get("leg"), "")
            mins = s.get("legmin")
            legtxt = ("%s%s" % (leg, (" · %d min" % mins) if mins else "")) if leg and s.get("leg") != "start" else ""
            kind = s.get("kind", "place")
            stops += ('<li class="stop k-%s">%s<div class="stime">%s</div><div class="sbody"><h3>%s</h3>%s%s<a class="smap" href="%s" target="_blank" rel="noopener">Open in Maps</a></div></li>'
                      % (kind, ('<div class="sleg">%s</div>' % legtxt) if legtxt else "", esc(s.get("t", "")), esc(s["name"]),
                         ('<p class="du">%s</p>' % esc(s["dur"])) if s.get("dur") else "",
                         ('<p class="nt">%s</p>' % esc(s["note"])) if s.get("note") else "", maps_q(s.get("q", s["name"]))))
        panels += ('<section id="day-%d" class="rpanel" data-n="%d"><div class="rhead"><p class="kick">Day %d · %s</p><h2>%s</h2><p class="muted">%s. %d stops, %d places to eat.</p>'
                   '<a class="act primary" href="%s" target="_blank" rel="noopener">Open live route</a></div><ol class="stops">%s</ol>'
                   '<a class="mapthumb" href="../assets/images/sri-lanka/maps/day-%d.webp" target="_blank" rel="noopener"><img src="../assets/images/sri-lanka/maps/day-%d.webp" alt="Map of day %d" loading="lazy"></a>'
                   '<p class="pn"><a href="day-%d.html">Full plan for day %d</a></p></section>'
                   % (n, n, n, esc(d["date"]), esc(d["title"]), esc(d["how"]), d["nstops"], d["nfood"], esc(d["gmaps"]), stops, n, n, n, n, n))
        IMAGES.add("../assets/images/sri-lanka/maps/day-%d.webp" % n)
    body = [hero("Sri Lanka 2027", "Routes", "One list for each day: the stay we leave, every stop and restaurant in order. In the morning press Open live route so Google Maps shows that moment's traffic. Times are planning estimates."),
            '<a class="act wide" href="%s" target="_blank" rel="noopener">Open the whole trip in Google Maps</a>' % esc(ROUTES["whole"]), chips, panels]
    (OUT / "routes.html").write_text(shell("Routes · Sri Lanka", "\n".join(body), "more.html", desc="Day routes", back=("more.html", "More"), bodycls="routes"), encoding="utf-8")


# ---------------------------------------------------------------- reminders
def build_reminders():
    data = json.dumps(REMINDERS, ensure_ascii=False)
    body = [hero("Sri Lanka 2027", "Reminders", "Every date for bookings, payments and permits, with a countdown."),
            '<div class="clocks"><div class="clock"><span>India</span><b data-tz="Asia/Kolkata">--:--</b></div><div class="clock"><span>Sri Lanka</span><b data-tz="Asia/Colombo">--:--</b></div></div>',
            '<a class="act wide" href="../assets/plans/sri-lanka-reminders.ics" target="_blank" rel="noopener">Add all dates to my calendar (.ics)</a>',
            '<section id="next" class="city"><h2>Next up</h2><div id="rem-next"></div></section>',
            '<section id="all" class="city"><h2>All dates</h2><div id="rem-all"></div></section>',
            '<script type="application/json" id="rem-data">%s</script>' % data.replace("</", "<\\/")]
    (OUT / "reminders.html").write_text(shell("Reminders · Sri Lanka", "\n".join(body), "more.html", desc="Booking and permit dates", back=("more.html", "More"), bodycls="rem"), encoding="utf-8")


# ---------------------------------------------------------------- wallet (tickets, money, guides)
GUIDES = [("sri-lanka-travel-guide.pdf", "Travel guide", "The whole trip, printable"),
          ("sri-lanka-booking-checklist.pdf", "Booking checklist", "What to book"),
          ("sri-lanka-stay-planner.pdf", "Stay planner", "Where we sleep"),
          ("sri-lanka-places.pdf", "Places list", "One page"),
          ("sri-lanka-sigiriya-guide.pdf", "Sigiriya guide", "For the climb"),
          ("sri-lanka-dambulla-guide.pdf", "Dambulla guide", "Cave temple"),
          ("sri-lanka-kandy-map.pdf", "Kandy map", "Days 3 and 4"),
          ("sri-lanka-nuwara-eliya-guide.pdf", "Nuwara Eliya guide", "Day 4"),
          ("sri-lanka-yala-guide.pdf", "Yala guide", "Safari"),
          ("sri-lanka-galle-guide.pdf", "Galle guide", "Day 9"),
          ("sri-lanka-colombo-cycle-map.pdf", "Colombo cycle map", "Days 1 and 2"),
          ("sri-lanka-drone-airspace.pdf", "Drone airspace map", "No-fly zones")]


def build_wallet():
    bk = read("sri-lanka-bookings.html")
    data = re.search(r'var DATA = "([^"]+)"', bk).group(1)
    fmap = re.search(r"function initFlightMap\(\) \{.*?\n\}\n", bk, re.S).group(0)
    guides = "".join('<a class="guide" href="../assets/plans/%s" target="_blank" rel="noopener"><strong>%s</strong><small>%s</small></a>' % (f, t, s) for f, t, s in GUIDES)
    fx = """<div class="fxcard"><div class="fxrow"><div class="fxbox"><img class="fl" id="fl-a" src="../assets/images/flags/in.svg" alt="" width="30" height="20"><input id="fx-amt" type="number" inputmode="decimal" min="0" step="any" value="1000" aria-label="Amount"><select id="fx-from" aria-label="From"><option>USD</option><option selected>INR</option><option>LKR</option></select></div>
<button type="button" id="fx-swap" class="swap" aria-label="Swap currencies">&#8645;</button>
<div class="fxbox res"><img class="fl" id="fl-b" src="../assets/images/flags/lk.svg" alt="" width="30" height="20"><output id="fx-out">...</output><select id="fx-to" aria-label="To"><option>USD</option><option>INR</option><option selected>LKR</option></select></div></div>
<p class="muted" id="fx-note">Loading the latest rate...</p></div>
<div class="fxgrid"><div class="fxc"><span>1 INR</span><b data-fx="INR-LKR">...</b><small>LKR</small></div><div class="fxc"><span>1 USD</span><b data-fx="USD-LKR">...</b><small>LKR</small></div><div class="fxc"><span>1 USD</span><b data-fx="USD-INR">...</b><small>INR</small></div><div class="fxc"><span>1 LKR</span><b data-fx="LKR-INR">...</b><small>INR</small></div></div>
<h3 class="sh">Quick price check</h3>
<p class="muted">Tap a price in Sri Lankan rupees to see it in Indian rupees, and what each of the 3 of us pays if we split it.</p>
<div class="chiprow" id="fx-quick"><button type="button" data-v="500">500</button><button type="button" data-v="1000">1,000</button><button type="button" data-v="2000">2,000</button><button type="button" data-v="3500">3,500</button><button type="button" data-v="5000">5,000</button><button type="button" data-v="10000">10,000</button></div>
<div class="fxcard" id="fx-split" hidden></div>
<h3 class="sh">Cash and cards</h3>
<ul class="plain"><li>Entry tickets at the big sites are paid in cash (LKR), so carry small notes.</li><li>Tuk-tuk and market prices are cash only. Agree the price before you get in.</li><li>Cards work in most cafés and hotels, and the shop adds its own margin.</li><li>The rate here is the mid-market rate. Banks and card terminals add 2 to 4%.</li></ul>"""
    sprite = re.search(r'<svg width="0" height="0".*?</svg>\n', bk, re.S).group(0)
    body = [sprite, hero("Sri Lanka 2027", "Wallet", "Tickets and documents, money and the guides, all in one place for when you are out."),
            '<nav class="seg" aria-label="Wallet"><a href="#tickets" data-t="tickets">Tickets</a><a href="#money" data-t="money">Money</a><a href="#guides" data-t="guides">Guides</a></nav>',
            '<section id="tickets" class="wtab"><h2>Tickets and documents</h2><p class="muted">Enter the website password once. This phone remembers it, so it opens by itself after that, and works without signal.</p>'
            '<div id="lock" class="lockcard"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/></svg><p>This page is locked.</p>'
            '<form id="lockform" autocomplete="off"><input id="pin" type="password" inputmode="numeric" placeholder="Password" aria-label="Password"><button type="submit" class="btn">Unlock</button></form>'
            '<label class="rem"><input type="checkbox" id="remember" checked> Remember it on this phone</label><p id="lockerr" class="err" role="alert"></p></div>'
            '<div id="vault" class="vault" hidden></div></section>',
            '<section id="money" class="wtab" hidden><h2>Currency</h2>%s</section>' % fx,
            '<section id="guides" class="wtab" hidden><h2>Guides and files</h2><div class="guides">%s'
            '<a class="guide" href="../assets/plans/sri-lanka-reminders.ics" target="_blank" rel="noopener"><strong>Calendar file</strong><small>Every booking and permit date (.ics)</small></a></div>'
            '<h3 class="sh">Offline</h3><p class="muted">Save the pages and photos now, on Wi-Fi, so everything works without signal. The tickets above are saved too.</p>'
            '<div class="btnrow"><button class="btn" id="offline" type="button">Save pages and photos</button><button class="btn ghost" id="offline-pdf" type="button">Also save the guide PDFs (30 MB)</button></div><p class="muted" id="offmsg" role="status"></p></section>' % guides,
            '<script>window.BK_DATA="%s";window.RATES=%s;</script>' % (data, json.dumps(RATES_FALLBACK)),
            '<script>%s</script>' % fmap]
    (OUT / "wallet.html").write_text(shell("Wallet · Sri Lanka", "\n".join(body), "wallet.html", desc="Tickets, money and guides", bodycls="wallet"), encoding="utf-8")


# ---------------------------------------------------------------- days list, today, more
def build_days():
    cards = ""
    for d in sorted(DAYS, key=lambda x: x["n"]):
        r = day_route(d["n"])
        stay = next((s["name"] for s in reversed(r["stops"]) if s.get("kind") == "stay"), "")
        cards += ('<a class="day" href="day-%d.html" data-day="%d" data-date="%s"><b>%d</b><span><strong>%s</strong><small>%s · %s</small><em>%s</em><u>%d stops · %d places to eat</u></span></a>'
                  % (d["n"], d["n"], d["date"].isoformat(), d["n"], esc(d["short"]), d["date"].strftime("%a %d %b"), esc(r["city"]),
                     ("Sleep: " + esc(re.sub(r"\s*\(.*?\)", "", stay))) if stay else "", r["nstops"], r["nfood"]))
    body = [hero("13 to 21 March 2027", "The 9 days", "Tap a day for the plan, places, tickets and where we eat."), '<div class="days">%s</div>' % cards]
    (OUT / "days.html").write_text(shell("The 9 days · Sri Lanka", "\n".join(body), "days.html", desc="Nine days"), encoding="utf-8")


def build_today():
    days = []
    for d in ROUTES["days"]:
        days.append(dict(n=d["n"], date=d["date"], title=d["title"], city=d["city"], how=d["how"], gmaps=d["gmaps"],
                         stops=[dict(t=s.get("t", ""), name=s["name"], kind=s.get("kind", ""), dur=s.get("dur", ""), note=s.get("note", ""), leg=s.get("leg", "")) for s in d["stops"]]))
    tiles = [("wallet.html#tickets", "Tickets", "Flights and stays", '<rect x="3" y="7" width="18" height="10" rx="2"/><path d="M9 7v10" stroke-dasharray="2 2"/>'),
             ("wallet.html#money", "Money", "INR, LKR, USD", '<circle cx="12" cy="12" r="9"/><path d="M14.8 9.3c-.5-.9-1.5-1.3-2.8-1.3-1.7 0-2.8.9-2.8 2.1 0 3 5.8 1.3 5.8 4.4 0 1.3-1.2 2.2-3 2.2-1.4 0-2.5-.5-3-1.5M12 6.5V8m0 8v1.5"/>'),
             ("routes.html", "Routes", "Stops and times", '<circle cx="6" cy="18" r="2"/><circle cx="18" cy="6" r="2"/><path d="M8 18h6a3 3 0 0 0 0-6h-4a3 3 0 0 1 0-6h6"/>'),
             ("reminders.html", "Reminders", "Dates and deadlines", '<path d="M6 17V11a6 6 0 0 1 12 0v6l2 2H4zM10 21h4"/>'),
             ("activities.html", "Activities", "Things to do", '<path d="M2 9c2.5-2 4.5-2 7 0s4.5 2 7 0 3-1.5 6 0M2 15c2.5-2 4.5-2 7 0s4.5 2 7 0 3-1.5 6 0"/>'),
             ("drone.html", "Drone", "Rules and zones", '<circle cx="12" cy="12" r="2"/><path d="M7 7l3 3M17 7l-3 3M7 17l3-3M17 17l-3-3"/><circle cx="6" cy="6" r="2"/><circle cx="18" cy="6" r="2"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/>')]
    tl = "".join('<a class="tile" href="%s"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><b>%s</b><small>%s</small></a>' % (h, ic, t, s) for h, t, s, ic in tiles)
    IMAGES.add("../assets/images/sri-lanka/app-poster.webp")
    body = ['<figure class="poster"><img src="../assets/images/sri-lanka/app-poster.webp" alt="Sri Lanka poster: Aditya, Hrishikesh and Shashank" width="832" height="1176"></figure>',
            '<p class="kick center">13 to 21 March 2027 &middot; Nine days by bus, train and tuk-tuk</p>',
            '<div id="today" class="todaycard"><p class="muted">Loading...</p></div>',
            '<div class="tiles">%s</div>' % tl,
            '<section class="city"><h2>Coming up</h2><div id="upnext"></div><p class="morelink"><a href="reminders.html">All reminders</a></p></section>',
            '<section class="city"><h2>Offline</h2><p class="muted">Open Wallet, then Guides, and save the pages and photos on Wi-Fi. Add this app to your Home Screen from the Share button.</p><a class="act" href="wallet.html#guides">Go to offline settings</a></section>',
            '<script type="application/json" id="trip-data">%s</script>' % json.dumps(days, ensure_ascii=False).replace("</", "<\\/"),
            '<script type="application/json" id="rem-data">%s</script>' % json.dumps(REMINDERS, ensure_ascii=False).replace("</", "<\\/")]
    (OUT / "index.html").write_text(shell("Sri Lanka 2027", "\n".join(body), "index.html", desc="Sri Lanka 13 to 21 March 2027", bodycls="today"), encoding="utf-8")


def build_more():
    items = [("routes.html", "Routes", "Stops and times, with live maps"), ("activities.html", "Activities", "Things to do"),
             ("reminders.html", "Reminders", "Booking, payment and permit dates"), ("drone.html", "Drone", "Rules, permit and packing"), ("scams.html", "Scams to avoid", "Hustles, fair prices, small notes"),
             ("info.html", "Plan info", "Budget, stays, tips and backups"), ("../plans/sri-lanka/", "Full website", "Desktop version")]
    li = "".join('<a class="row" href="%s"><span><strong>%s</strong><small>%s</small></span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></a>' % (h, t, s) for h, t, s in items)
    body = [hero("Sri Lanka 2027", "More", "Everything else from the plan."), '<div class="rows">%s</div>' % li]
    (OUT / "more.html").write_text(shell("More · Sri Lanka 2027", "\n".join(body), "more.html", desc="More"), encoding="utf-8")


# ---------------------------------------------------------------- run
for n in range(1, 10):
    build_day(n)
build_days()
build_today()
build_eat()
build_activities()
build_drone()
build_scams()
build_info()
build_routes()
build_reminders()
build_wallet()
build_more()

files = sorted(p.name for p in OUT.glob("*.html"))
ENC = sorted("../assets/plans/bookings/%s" % p.name for p in (ROOT / "assets" / "plans" / "bookings").glob("*.enc"))
PDFS = sorted("../assets/plans/%s" % p.name for p in (ROOT / "assets" / "plans").glob("*.pdf"))
FLAGS = ["../assets/images/flags/in.svg", "../assets/images/flags/lk.svg", "../assets/images/flags/us.svg", "../assets/images/indigo-logo.png", "../assets/images/seatmap-front.png"]
import shutil
(OUT / "models").mkdir(exist_ok=True)
for src_name, dst in MODEL_FILES.items():
    shutil.copy(ROOT / "assets" / src_name, OUT / dst)
for js in ("sigiriya3d.js", "galle3d.js"):
    shutil.copy(ROOT / "assets" / "js" / js, OUT / js)
(OUT / "app.css").touch(); (OUT / "app.js").touch()
version = hashlib.sha1("".join((OUT / f).read_text() for f in files).encode() + (OUT / "app.css").read_bytes() + (OUT / "app.js").read_bytes()).hexdigest()[:10]
(OUT / "precache.json").write_text(json.dumps({"version": version, "pages": files, "images": sorted(IMAGES | set(FLAGS)), "docs": ENC, "pdfs": PDFS}, indent=0))
print("built", len(files), "pages,", len(IMAGES), "images, version", version)

sw = """/* generated by tools/build_mobile.py */
const V = 'sl-m-%s', IMG = 'sl-m-img';
const CORE = ['./', 'app.css', 'app.js', 'pdfjs/pdf.min.mjs', 'pdfjs/pdf.worker.min.mjs', 'manifest.webmanifest', 'icon-180.png', 'icon-192.png', 'icon-512.png'].concat(%s).concat(%s);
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
""" % (version, json.dumps(THREED_ASSETS), json.dumps(files))
(OUT / "sw.js").write_text(sw)
