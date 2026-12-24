#!/usr/bin/env python3
"""Build the printable travel guide (PDF) for a trip, in the same style as the Sri Lanka guide.

Reads _trips/<slug>.md (what it cost) and _data/guides/<slug>.yml (everything else), draws the maps with
build_trip_maps.py, writes one HTML page, and prints it to assets/maps/<slug>-travel-guide.pdf with Chrome.

How to write the .yml: tools/GUIDES.md. Mysore is the model.
Usage:  python3 tools/build_trip_guide.py mysore [--out DIR]
Needs:  pip install reportlab pyyaml pillow   (reportlab makes the QR codes), and Google Chrome.
"""
import base64, html, io, json, os, subprocess, sys, tempfile, time, urllib.parse as up
import yaml
from PIL import Image
from reportlab.graphics.barcode.qrencoder import QRCode, QRErrorCorrectLevel
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_trip_maps as maps

ROOT = maps.ROOT
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SITE = "https://gdncomm-aditya-kanoi.github.io/Travel-Train/trips/%s/"
e = lambda s: html.escape(str(s), quote=True)


def qr(url, mm):
    q = QRCode(None, QRErrorCorrectLevel.M); q.addData(url); q.make()
    n = q.getModuleCount()
    d = "".join("M%d %dh1v1h-1z" % (c + 2, r + 2) for r in range(n) for c in range(n) if q.isDark(r, c))
    return '<a href="%s"><svg class="qr" style="width:%smm;height:%smm" viewBox="0 0 %d %d" shape-rendering="crispEdges"><path d="%s"/></svg></a>' % (e(url), mm, mm, n + 4, n + 4, d)


def uri(img, q=86):
    b = io.BytesIO(); img.convert("RGB").save(b, "JPEG", quality=q)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def css(c):
    return """
@page { size: A4; margin: 12mm 12mm 15mm; @bottom-center { content: "%s · page " counter(page); font: 8pt Helvetica, Arial, sans-serif; color: #555; } }
@page cover { margin: 0; @bottom-center { content: none; } }
:root { --m: %s; --a: %s; --d: %s; }
* { box-sizing: border-box; } html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font: 9.6pt/1.35 Helvetica, Arial, sans-serif; color: #111; margin: 0; } a { color: inherit; text-decoration: none; }
section { break-before: page; } h1, h2, h3, p { margin: 0; }
h2 { font-size: 18pt; color: var(--m); border-bottom: 2px solid var(--m); padding-bottom: 2mm; margin-bottom: 4mm; }
h3 { font-size: 11.5pt; margin: 5mm 0 2mm; color: var(--m); break-after: avoid; } .small { font-size: 8.2pt; color: #444; margin-top: 2mm; }
.cover { page: cover; break-before: auto; width: 210mm; height: 297mm; background: var(--a); padding: 9mm; text-align: center; overflow: hidden; }
.cover .in { height: 100%%; border: 1.6mm solid var(--m); outline: .7mm dashed var(--m); outline-offset: 1.6mm; padding: 8mm 9mm; display: flex; flex-direction: column; }
.cover .loc { font: 700 30pt/1.2 "Kannada Sangam MN", "Kannada MN", "Kohinoor Devanagari", sans-serif; color: var(--m); }
.cover h1 { font: 900 78pt/1 "Arial Black", Impact, sans-serif; letter-spacing: -1mm; color: var(--m); text-shadow: 1mm 1mm 0 #fff; margin: 0 -8mm 5mm; }
.cover .ph { flex: 1; min-height: 0; border: 1.6mm solid var(--d); background-size: cover; background-position: center; }
.cover .strip { background: var(--m); color: #fff; font: 700 11pt/1 Helvetica, sans-serif; letter-spacing: .5mm; padding: 3.5mm 0; }
.cover .it { font: 900 32pt/1.1 "Arial Black", Impact, sans-serif; color: var(--d); margin-top: 6mm; }
.cover .kk { font: 700 13pt/1.3 Helvetica, sans-serif; color: var(--d); margin-top: 2mm; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 8mm; } .two h3:first-child { margin-top: 0; }
ol, ul { margin: 0; padding-left: 5mm; } li { margin-bottom: 1.3mm; }
.warn { border: 1px solid var(--m); border-left-width: 3mm; background: #fbf3e2; padding: 2.5mm 3.5mm; margin: 4mm 0; break-inside: avoid; }
.facts, .chk, .bl, .map { margin-right: .4mm; } .map { width: calc(100%% - .4mm); display: block; border: 1px solid #555; }
table { border-collapse: collapse; width: 100%%; } thead { display: table-header-group; } tr { break-inside: avoid; }
th { text-align: left; font-size: 8.2pt; background: var(--d); color: #fff; padding: 1.7mm 2mm; } td { border-bottom: 1px solid #aaa; padding: 2mm; vertical-align: top; }
td b { font-size: 10pt; } .n { font-size: 8.5pt; color: #333; margin-top: .6mm; }
.box { display: inline-block; width: 4.8mm; height: 4.8mm; border: 1.3px solid #111; border-radius: 1mm; flex: none; } td.ck, th.ck { width: 11mm; text-align: center; }
.pin { display: inline-flex; width: 5mm; height: 5mm; border-radius: 50%%; background: #111; color: #fff; font: 700 7.5pt/1 Helvetica; align-items: center; justify-content: center; flex: none; }
.qr { display: block; } .qc { display: flex; gap: 2mm; align-items: center; } td.q { width: 27mm; } td.t { width: 20mm; white-space: nowrap; } td.nt, th.nt { width: 34mm; }
.head { display: flex; align-items: center; gap: 5mm; border-bottom: 2px solid var(--m); padding-bottom: 3mm; margin-bottom: 4mm; } .head .r { margin-left: auto; text-align: center; font-size: 7.5pt; }
.dn { font-size: 25pt; font-weight: 800; background: var(--m); color: #fff; padding: 2mm 4.5mm; border-radius: 2mm; white-space: nowrap; } .dn.s { font-size: 13pt; padding: 1.2mm 3mm; }
.dt { font-size: 16pt; font-weight: 800; line-height: 1.15; } .tag { font-size: 9pt; color: #444; margin-bottom: 1mm; }
.facts { display: grid; grid-template-columns: repeat(4, 1fr); border: 1px solid #999; margin-bottom: 4mm; } .facts div { padding: 2mm 2.5mm; border-left: 1px solid #ccc; font-size: 8.8pt; } .facts div:first-child { border: 0; } .facts b { display: block; color: var(--m); font-size: 8pt; }
.pins { columns: 2; column-gap: 8mm; margin: 3mm 0 0; padding: 0; list-style: none; } .pins li { display: flex; gap: 2mm; align-items: center; break-inside: avoid; margin-bottom: 1.6mm; }
.chk { border: 1px solid #111; padding: 2.5mm 3.5mm; margin-top: 4mm; break-inside: avoid; } .chk ul { list-style: none; padding: 0; margin-top: 2mm; display: grid; grid-template-columns: 1fr 1fr; gap: 0 6mm; } .chk li { display: flex; gap: 2.5mm; margin-bottom: 1.8mm; }
.bl { border: 1px dashed #111; padding: 3mm 3.5mm; margin: 4mm 0 0; display: flex; gap: 5mm; font-size: 9pt; } .bl span { flex: 1; display: flex; gap: 2mm; white-space: nowrap; } .bl i { flex: 1; border-bottom: 1px solid #111; }
.wx { table-layout: fixed; text-align: center; font-size: 8.8pt; } .wx th, .wx td { text-align: center; padding: 1.4mm .5mm; } .wx th:first-child, .wx td:first-child { width: 25mm; text-align: left; padding-left: 2mm; }
.num { text-align: right; white-space: nowrap; } .lines { height: 215mm; background: repeating-linear-gradient(#fff 0 8.8mm, #aaa 8.8mm 9mm); }
""" % (e(c["title"]), c["colors"]["main"], c["colors"]["accent"], c["colors"]["dark"])


def build(slug, out):
    g = yaml.safe_load(open(os.path.join(ROOT, "_data", "guides", slug + ".yml"), encoding="utf-8"))
    trip = maps.front(os.path.join(ROOT, "_trips", slug + ".md"))
    P, order = g["places"], list(g["places"])
    full = lambda q: q[1:] if q.startswith("=") else q + ", " + g["city"]      # "=..." is searched exactly as written
    find = lambda q: "https://www.google.com/maps/search/?api=1&query=" + up.quote_plus(full(q))
    ask = lambda k: up.quote_plus(full(P[k]["q"]))
    base = int(trip.get("day_start") or 1) - 1
    base = int(g.get("day_start", base + 1)) - 1

    def way(ks, mode="driving"):
        mid = "%7C".join(ask(k) for k in ks[1:-1])
        return "https://www.google.com/maps/dir/?api=1&origin=%s&destination=%s&waypoints=%s&travelmode=%s" % (ask(ks[0]), ask(ks[-1]), mid, mode)

    def draw(i, ks, size, lines=True, far=()):
        img = maps.render("guide-" + slug, i, {"stops": [dict(P[k], far=k in far) for k in ks], "lines": lines}, size)
        return '<img class="map" src="%s" alt="Map">' % uri(img)

    def pins(ks):
        return '<ul class="pins">%s</ul>' % "".join('<li><span class="pin">%d</span><span><b>%s</b><br><span class="small">%s</span></span></li>' % (i + 1, e(P[k]["name"]), e(P[k]["area"])) for i, k in enumerate(ks))

    def checks(title, items):
        return '<div class="chk"><b>%s</b><ul>%s</ul></div>' % (e(title), "".join('<li><span class="box"></span>%s</li>' % e(x) for x in items))

    def table(heads, rows, cls=""):
        return '<table class="%s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (cls, "".join(heads), "".join("<tr>%s</tr>" % "".join(r) for r in rows))
    td = lambda s, c="": '<td class="%s">%s</td>' % (c, s)
    th = lambda s, c="": '<th class="%s">%s</th>' % (c, s)
    tick = td('<span class="box"></span>', "ck")
    def strip(items, cls=""):
        if not items: return ""
        return '<div class="ps %s">%s</div>' % (cls, "".join('<figure><div style="background-image:url(%s)"></div><figcaption>%s</figcaption></figure>' % (photo_uri(f), e(c)) for f, c in items))

    def photo_uri(f):
        img = Image.open(os.path.join(ROOT, "assets", "images", slug, f)).convert("RGB")
        w, h = img.size
        if (w, h) == (1080, 1350): img = img.crop((60, 60, 1020, 1290))      # Instagram frames: leave out the paper border
        img.thumbnail((760, 760)); return uri(img, 82)
    o = []

    photo = Image.open(os.path.join(ROOT, "assets", "images", slug, g["cover_photo"]))
    if g.get("cover_crop"): photo = photo.crop(g["cover_crop"])
    lines = g["cover_word"] if isinstance(g["cover_word"], list) else [g["cover_word"]]
    word = "<br>".join(e(w) for w in lines); fit = min(78 if len(lines) == 1 else 56, 490 // max(len(w) for w in lines))
    o.append('<section class="cover"><div class="in"><div class="loc">%s</div><h1 style="font-size:SIZEpt">%s</h1><div class="ph" style="background-image:url(%s)"></div><div class="strip">%s</div><div class="it">TRAVEL GUIDE</div><div class="kk">%s</div></div></section>'
             % (e(g["cover_local"]), word, uri(photo, 90), e(g["cover_strip"]), e(g["kicker"])))
    o[-1] = o[-1].replace("SIZEpt", "%dpt" % fit)

    o.append('<section><h2>How to use this guide</h2><p>%s</p><div class="warn"><b>%s.</b> %s</div><div class="two"><div><h3>What is inside</h3><ol><li><b>The route.</b> One map with every place.</li><li><b>Before you go.</b> Bookings, packing, stay and weather.</li><li><b>Day by day.</b> Two pages a day: a map, then a timetable.</li><li><b>FOODLINE</b> by name.</li><li><b>Prices, closing days and backup plans.</b></li><li><b>Every place in a list,</b> what it cost, contacts and notes.</li></ol></div><div><h3>The codes</h3><ul><li>Point your phone camera at a code to open the place in Google Maps.</li><li>On a phone or computer, tap the code instead.</li><li>The big code on each day opens the whole route.</li><li>Codes need internet, so save the offline map before you go.</li></ul><h3>Printing</h3><ul><li>A4, 100 percent, one-sided if you want to write on the back.</li><li>Tick the box when a stop is done.</li></ul></div></div><h3>Read it online</h3><div class="qc">%s<span>The trip page has more photos and any later changes.</span></div></section>'
    if "FOODLINE" in o[-1]: o[-1] = o[-1].replace("FOODLINE", "Food, shops and more places to see," if g.get("shops") else "Food and more places to see,")
             % (e(g["intro"]), e(g["pick_days"]["title"]), e(g["pick_days"]["text"]), qr(SITE % slug, 28)))

    o.append('<section class="ov"><h2>The route</h2>%s%s%s<p class="small">Pins only. The days have their own maps with the roads.</p></section>' % (
        table([th("Day"), th("Night"), th("What we do")], [[td("<b>%s</b>" % e(a)), td(e(b)), td(e(c))] for a, b, c in g["route_table"]]),
        '<div style="height:4mm"></div>' + draw(0, order, (1500, 1080) if len(order) < 19 else (1500, 900), False, g.get("overview_far") or ()), pins(order)))

    wx = g["weather"]; stay = g["stay"]; stay_q = stay.get("q") or P["zostel"]["q"]; stay_name = stay.get("name") or P["zostel"]["name"]
    o.append('<section><h2>Before you go</h2>%s%s<h3>%s</h3><div class="qc">%s<span><b>%s.</b> %s</span></div><h3>%s</h3>%s<p class="small">%s</p></section>' % (
        table([th("Done", "ck"), th("What"), th("When and where"), th("Booking number, notes", "nt")], [[tick, td("<b>%s</b><div class=n>%s</div>" % (e(a), e(b))), td(e(c)), td("")] for a, b, c in g["before"]]),
        checks("Carry", g["carry"]), e(stay.get("title", "Where to sleep")), qr(find(stay_q), 22), e(stay_name), e(stay["text"]), e(g["weather_title"]),
        table([th("")] + [th(w[0]) for w in wx], [[td("High")] + [td("%d°" % w[1]) for w in wx], [td("Low")] + [td("%d°" % w[2]) for w in wx], [td("Rainy days")] + [td("%d%%" % w[3]) for w in wx]], "wx"), e(g["weather_note"])))

    for i, d in enumerate(g["days"]):
        o.append('<section><div class="head"><span class="dn">DAY %d</span><div><div class="tag">%s</div><div class="dt">%s</div></div><div class="r">%s</div></div><div class="facts">%s</div>%s<p class="small">%s</p>%s%s</section>' % (
            base + i + 1, e(d["tag"]), e(d["title"]), qr(way(d["route"], d.get("mode", "driving")), 30) + " The whole day" if d.get("route") else "", "".join("<div><b>%s</b>%s</div>" % (e(a), e(b)) for a, b in d["facts"]), draw(i + 1, d["map"], (1500, 1000) if len(d["map"]) < 9 else (1500, 860), d.get("lines", True), d.get("far") or ()), e(d["map_note"]), pins(d["map"]),
            checks("Carry today", d["carry"])))
        rows = []
        for t, dur, what, note, ks in d["rows"]:
            code = "".join('<div class="qc"><span class="pin">%d</span>%s</div>' % (d["map"].index(k) + 1, qr(find(P[k]["q"]), 15)) for k in ks)
            rows.append([tick, td("<b>%s</b><div class=n>%s</div>" % (t, e(dur)), "t"), td("<b>%s</b><div class=n>%s</div>" % (e(what), e(note))), td(code, "q"), td("", "nt")])
        o.append('<section><div class="head"><span class="dn s">DAY %d</span><div class="dt" style="font-size:13pt">%s</div></div>%s<div class="bl">%s</div></section>' % (base + i + 1, e(d["title"]), table([th("Done", "ck"), th("Time"), th("Where and what"), th("Map no. and code"), th("My notes", "nt")], rows), "".join("<span>%s <i></i></span>" % e(b) for b in d["blanks"]) + "</div>" + strip(d.get("photos")) + "<div>"))

    names = lambda rows: table([th("Done", "ck"), th("Name"), th("Where"), th("What"), th("Code")], [[tick, td("<b>%s</b>" % e(a)), td(e(b)), td(e(c)), td(qr(find(q), 12.5))] for a, b, c, q in rows], "fs")
    o.append('<section><h2>%s</h2><p style="margin-bottom:3mm">%s</p>%s%s</section>' % (e(g["food_title"]), e(g["food_note"]), names(g["food"]), strip(g.get("dishes"), "big")))
    food_page = len(o)
    if g.get("shops"):
        o.append('<section><h2>%s</h2>%s%s</section>' % (e(g["shops_title"]), names(g["shops"]), strip(g.get("shop_photos"), "big")))
    if g.get("extras"):
        o.append('<section><h2>%s</h2><p style="margin-bottom:4mm">%s</p>%s</section>' % (e(g["extras_title"]), e(g["extras_note"]), "".join(
            '<div class="ex"><div class="im" style="background-image:url(%s)"></div><div class="tx"><b>%s</b><div class="n">%s</div><p>%s</p><p class="n"><b>Open and price:</b> %s</p><p class="n"><b>Fits:</b> %s</p></div>%s</div>' % (photo_uri(p), e(n), e(w), e(y), e(h), e(f), qr(find(q), 17)) for p, n, w, y, h, f, q in g["extras"])))

    o.append('<section><h2>Prices, timings and closing days</h2>%s<p class="small">%s</p><h3 style="font-size:14pt;margin-top:7mm">Backup plans</h3>%s</section>' % (
        table([th("Place"), th("Open"), th("Closed"), th("Per person")], [[td("<b>%s</b>" % e(r[0]))] + [td(e(x)) for x in r[1:]] for r in g["prices"]]), e(g["prices_note"]),
        table([th("If this happens"), th("Do this")], [[td("<b>%s</b>" % e(a)), td(e(b))] for a, b in g["backup"]])))

    day_of = lambda k: ", ".join(str(base + i + 1) for i, d in enumerate(g["days"]) if k in d["map"])
    o.append('<section><h2>Every place, in one list</h2>%s</section>' % table([th("Done", "ck"), th("No."), th("Place"), th("Type"), th("Day"), th("Code"), th("Rating, notes", "nt")],
             [[tick, td('<span class="pin">%d</span>' % (i + 1)), td("<b>%s</b><div class=n>%s</div>" % (e(P[k]["name"]), e(P[k]["area"]))), td(e(P[k]["type"])), td(day_of(k)), td(qr(find(P[k]["q"]), 11.8)), td("")] for i, k in enumerate(order)], "pl"))

    cs = trip.get("credits") or []
    credit = "Photos: Aditya Kanoi" + (", except these, cropped to fit: " + "; ".join('<a href="%s">%s</a> by %s (%s)' % (e(c.get("source") or "#"), e(c["title"]), e(c["author"]), e(c["license"])) for c in cs) if cs else "") + "."
    ex = trip.get("expenses") or []; tot = sum(x["amount"] for x in ex)
    o.append('<section>%s<h3 style="font-size:14pt;margin-top:7mm">Contacts</h3>%s<h3 style="font-size:14pt;margin-top:7mm">Photo and map credits</h3><p class="small">%s</p><p class="small">Map data © OpenStreetMap contributors (ODbL). Weather: Open-Meteo.</p></section>' % (
        '<h2>What it cost me</h2><p style="margin-bottom:3mm">In rupees, %s.</p>' % e(trip.get("cost_note") or "per person") + table([th("What"), th("Includes"), th("I paid", "num"), th("My budget", "nt")], [[td("<b>%s</b>" % e(x["category"])), td(e(x["note"])), td("₹{:,}".format(x["amount"]) if x["amount"] else "—", "num"), td("")] for x in ex] + [[td("<b>Total</b>"), td(""), td("<b>₹{:,}</b>".format(tot), "num"), td("")]]) if tot else "<h2>Contacts and credits</h2>",
        table([th("Who"), th("Number")], [[td("<b>%s</b>" % e(a)), td(e(b))] for a, b in g["contacts"]]), credit))
    o.append('<section><h2>Trip notes</h2><div class="lines"></div></section>')

    os.makedirs(out, exist_ok=True)
    work = tempfile.mkdtemp(prefix="guide-")
    page, pdf = os.path.join(work, slug + ".html"), os.path.join(out, slug + "-travel-guide.pdf")
    open(page, "w", encoding="utf-8").write('<!doctype html><html lang="en"><meta charset="utf-8"><title>%s travel guide</title><style>%s</style><body>%s</body></html>' % (e(g["title"]), css(g) + ".pl td{padding:1.1mm 2mm;vertical-align:middle} .fs td{padding:1.3mm 2mm;vertical-align:middle} .fs td:nth-child(2){width:48mm} .fs td:nth-child(3){width:44mm} .ov .pins{columns:3;column-gap:5mm} .ov .pins b{font-size:9pt} .ov .pins li{margin-bottom:1.2mm} .ps{display:flex;gap:3mm;margin-top:4mm;break-inside:avoid} .ps figure{flex:1;margin:0} .ps figure div{height:36mm;background-size:cover;background-position:center;border-radius:1.5mm} .ps.big figure div{height:46mm} .ps figcaption{font-size:8.2pt;margin-top:1mm;color:#333} .ex{display:flex;gap:4mm;align-items:center;border-bottom:1px solid #aaa;padding:0 0 3.5mm;margin-bottom:3.5mm;break-inside:avoid} .ex .im{width:62mm;height:39mm;flex:none;background-size:cover;background-position:center;border-radius:1.5mm} .ex .tx{flex:1} .ex .tx>b{font-size:12pt;color:var(--m)} .ex p{margin-top:1.2mm} .ex a{flex:none}", "".join(o)))
    if os.path.exists(pdf): os.remove(pdf)
    p = subprocess.Popen([CHROME, "--headless", "--disable-gpu", "--no-first-run", "--user-data-dir=" + os.path.join(work, "p"), "--no-pdf-header-footer", "--print-to-pdf=" + pdf, "file://" + page], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    last = -1
    for _ in range(90):                       # Chrome can hang after printing, so stop it once the file is complete
        time.sleep(0.5)
        size = os.path.getsize(pdf) if os.path.exists(pdf) else -1
        if p.poll() is not None or (size > 0 and size == last): break
        last = size
    if p.poll() is None: p.kill()
    if not os.path.exists(pdf): sys.exit("Chrome did not write the PDF")
    previews(slug, g, pdf, food_page, len(o))
    print(pdf, os.path.getsize(pdf) // 1024, "KB")


SWIFT = """import PDFKit
let a = CommandLine.arguments, d = PDFDocument(url: URL(fileURLWithPath: a[1]))!
for i in 0..<d.pageCount { print((d.page(at: i)!.string ?? "").count) }
for n in a[3...] { let p = d.page(at: Int(n)! - 1)!, i = p.thumbnail(of: NSSize(width: 1280, height: 1812), for: .mediaBox)
  try! NSBitmapImageRep(data: i.tiffRepresentation!)!.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: a[2] + n + ".png")) }"""


def previews(slug, g, pdf, food_page, sections):
    """Pictures of a few pages, plus the page count and size, for the download section on the trip page (macOS only)."""
    work = tempfile.mkdtemp(prefix="guide-"); src = os.path.join(work, "p.swift"); open(src, "w").write(SWIFT)
    nums = [str(n) for n in [1, 5, food_page]]
    chars = [int(n) for n in subprocess.run(["swift", src, pdf, work + "/", *nums], capture_output=True, text=True, check=True).stdout.split()]
    pages = len(chars)
    if pages > sections: print("SPILL: %d pages for %d sections. Look at the pages with little text: %s" % (pages, sections, [i + 1 for i, n in enumerate(chars) if n < 260 and 0 < i < pages - 1]))
    for i, n in enumerate(nums):
        img = Image.open(os.path.join(work, n + ".png")).convert("RGB").resize((640, 906), Image.LANCZOS)
        img.save(os.path.join(ROOT, "assets", "images", slug, "guide-%d.webp" % (i + 1)), "WEBP", quality=82, method=6)
    os.makedirs(os.path.join(ROOT, "_data", "guide_info"), exist_ok=True)      # one file a trip, read by _includes/trip-guide.html
    info = {"pages": pages, "mb": round(os.path.getsize(pdf) / 1e6, 1), "inside": g["inside"]}
    json.dump(info, open(os.path.join(ROOT, "_data", "guide_info", slug + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    a = sys.argv[1:]
    out = os.path.join(ROOT, "assets", "maps")
    if "--out" in a: i = a.index("--out"); out = a[i + 1]; del a[i:i + 2]
    if not a: sys.exit(__doc__)
    for s in a: build(s, out)
