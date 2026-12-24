#!/usr/bin/env python3
"""Draw a static day map for every day of every trip page, in the same style as the Sri Lanka maps.

Reads the `days:` stops (name, lat, lng, optional `far`/`return`) from _trips/*.md, fetches roads, railway,
coast, lakes and place names from OpenStreetMap through the Overpass API, follows real roads between stops with
the public OSRM demo server (straight dashed lines where that fails), and writes
assets/images/<slug>/maps/day-N.webp.

Days with a long stop list get a tall map, zoomed in on the route, so it ends level with the list. Their sizes
(width, height in pixels, twice the size on the page) are in _data/map_sizes.json, one entry per day; null = 16:10.

Usage:  python3 tools/build_trip_maps.py [slug ...]        (no slug = every trip; --tall = only the tall maps)
Cache:  .map-cache/ (not committed). Delete it to refetch.
"""
import collections, hashlib, json, math, os, subprocess, sys, time, urllib.parse
import yaml
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".map-cache")
UA = "travel-train-map-builder/1.0 (personal travel journal)"
OVERPASS = ["https://overpass-api.de/api/interpreter", "https://overpass.kumi.systems/api/interpreter"]
W, H = 1600, 1000          # output size, 16:10
SS = 2                     # supersampling
FONT_PATHS = ["/System/Library/Fonts/Helvetica.ttc", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"]

BG, SEA, SEA_LINE, LAKE = (245, 242, 233), (207, 228, 240), (127, 176, 204), (207, 228, 240)
ROUTE, PIN, INK = (168, 66, 10), (17, 17, 17), (96, 88, 72)
ROAD_W = {"track": 0.25, "path": 0.2, "motorway": 1.5, "trunk": 1.4, "primary": 1.2, "secondary": 0.9, "tertiary": 0.6, "unclassified": 0.4, "residential": 0.3}
ROAD_C = {"track": (214, 190, 150), "path": (214, 190, 150), "motorway": (233, 161, 108), "trunk": (239, 183, 132), "primary": (243, 207, 155), "secondary": (247, 227, 184),
          "tertiary": (255, 255, 255), "unclassified": (255, 255, 255), "residential": (255, 255, 255)}
ORDER = ["path", "track", "residential", "unclassified", "tertiary", "secondary", "primary", "trunk", "motorway"]


def font(size, bold=True):
    for p in FONT_PATHS:
        try:
            return ImageFont.truetype(p, size, index=1 if bold and p.endswith(".ttc") else 0)
        except Exception:
            pass
    return ImageFont.load_default()


def world(lat, lon, z):
    n = 256 * (2 ** z)
    x = (lon + 180.0) / 360.0 * n
    s = math.sin(math.radians(lat))
    y = (0.5 - math.log((1 + s) / (1 - s)) / (4 * math.pi)) * n
    return x, y


def unworld(x, y, z):
    n = 256 * (2 ** z)
    return math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y / n)))), x / n * 360.0 - 180.0


def http(url, data=None, timeout=120):
    """Fetch with curl (the macOS system Python has no CA bundle, so urllib fails on https)."""
    cmd = ["curl", "-sS", "--fail", "-m", str(timeout), "-A", UA]
    if data is not None:
        cmd += ["--data-binary", data.decode() if isinstance(data, bytes) else data]
    cmd.append(url)
    return subprocess.run(cmd, capture_output=True, check=True).stdout


def cached(name, fn):
    os.makedirs(CACHE, exist_ok=True)
    f = os.path.join(CACHE, name)
    if os.path.exists(f):
        return json.load(open(f))
    v = fn()
    json.dump(v, open(f, "w"))
    return v


def overpass(key, s, w, n, e, span_km):
    hw = "motorway|trunk|primary|secondary"
    if span_km < 60: hw += "|tertiary"
    if span_km < 25: hw += "|unclassified"
    if span_km < 6: hw += "|residential"
    trail = "|track|path" if span_km < 40 else ""
    pl = "city|town" + ("|village" if span_km < 60 else "") + ("|suburb|hamlet" if span_km < 14 else "")
    q = ('[out:json][timeout:90];(way["highway"~"^(%s)$"](%f,%f,%f,%f);way["natural"="coastline"](%f,%f,%f,%f);'
         'way["natural"="water"](%f,%f,%f,%f);way["railway"="rail"](%f,%f,%f,%f);'
         'way["waterway"~"^(river)$"](%f,%f,%f,%f);node["natural"="peak"]["name"](%f,%f,%f,%f);'
         'node["place"~"^(%s)$"](%f,%f,%f,%f););out geom;') % ((hw + trail,) + (s, w, n, e) * 6 + (pl, s, w, n, e))
    def go():
        for attempt in range(4):
            for ep in OVERPASS:
                try:
                    out = http(ep, urllib.parse.urlencode({"data": q}).encode())
                    j = json.loads(out)
                    time.sleep(1.5)
                    return j
                except Exception:
                    time.sleep(6)
        raise RuntimeError("Overpass failed for " + key)
    return cached("ovp-%s.json" % key, go)


def osrm(a, b):
    """Road geometry between two (lat, lon) points, or None."""
    foot = km(a, b) < 4
    key = "osrm-%s-%.4f-%.4f-%.4f-%.4f.json" % ("foot" if foot else "car", a[0], a[1], b[0], b[1])
    def go():
        host = "https://routing.openstreetmap.de/routed-foot" if foot else "https://router.project-osrm.org"
        url = "%s/route/v1/driving/%f,%f;%f,%f?overview=full&geometries=geojson" % (host, a[1], a[0], b[1], b[0])
        try:
            j = json.loads(http(url, timeout=40))
            time.sleep(0.4)
            if j.get("routes"):
                return j["routes"][0]["geometry"]["coordinates"]
            return []          # OSRM answered but found no road route
        except Exception:
            raise RuntimeError("osrm failed")
    try:
        return cached(key, go) or None
    except RuntimeError:
        return None


def km(a, b):
    return math.hypot((a[0] - b[0]) * 111.0, (a[1] - b[1]) * 111.0 * math.cos(math.radians(a[0])))


def spread(pin_px, r, w, h):
    """Move pins that cover each other apart, keeping them on the canvas. Repeat visits to one place also separate."""
    out = [[x + 0.01 * i, y + 0.013 * i] for i, (x, y) in enumerate(pin_px)]
    gap, edge = 2.25 * r, 1.4 * r
    for _ in range(300):
        moved = False
        for i in range(len(out)):
            for k in range(i):
                dx, dy = out[i][0] - out[k][0], out[i][1] - out[k][1]
                dd = math.hypot(dx, dy) or 0.001
                if dd < gap:
                    push = (gap - dd) / 2 + 0.5
                    out[i][0] += dx / dd * push; out[i][1] += dy / dd * push
                    out[k][0] -= dx / dd * push; out[k][1] -= dy / dd * push
                    moved = True
        for i, q in enumerate(out):
            if 0 <= pin_px[i][0] <= w and 0 <= pin_px[i][1] <= h:
                q[0] = min(max(q[0], edge), w - edge); q[1] = min(max(q[1], edge), h - edge)
        if not moved: break
    return [tuple(q) for q in out]


def road(a, b, size):
    """The road route between two stops, or None. On tall maps a wild detour (a trek, or a stop off the road) is dropped."""
    geom = osrm(a, b) if km(a, b) < 400 else None
    if geom and size:
        length = sum(km((p[1], p[0]), (q[1], q[0])) for p, q in zip(geom, geom[1:]))
        if length > 4 * km(a, b) + 2: return None
    return geom


def standard_area(near):
    """The area (south, west, north, east) the standard 16:10 map of these stops covers."""
    z = 12
    x0, y1 = world(min(p[0] for p in near), min(p[1] for p in near), z)
    x1, y0 = world(max(p[0] for p in near), max(p[1] for p in near), z)
    w = max((x1 - x0) * 1.9, (y1 - y0) * 1.9 * W / H)
    h = w * H / W
    n, west = unworld((x0 + x1) / 2 - w / 2, (y0 + y1) / 2 - h / 2, z)
    s, east = unworld((x0 + x1) / 2 + w / 2, (y0 + y1) / 2 + h / 2, z)
    return s, west, n, east


def render(slug, di, day, size=None):
    W, H = size or (globals()["W"], globals()["H"])
    stops = day.get("stops") or []
    pts = [(float(s["lat"]), float(s["lng"]), s) for s in stops if s.get("lat") is not None and s.get("lng") is not None]
    if not pts:
        return None
    # the page numbers every stop, also those with no position, so the pins use the same numbers
    nums = [k + 1 for k, s in enumerate(stops) if s.get("lat") is not None and s.get("lng") is not None]
    near = [p for p in pts if not p[2].get("far")] or pts
    lats = [p[0] for p in near]; lons = [p[1] for p in near]
    lat0, lat1, lon0, lon1 = min(lats), max(lats), min(lons), max(lons)
    pad = 0.45
    if size:                              # tall maps are zoomed in closer, but keep the whole road route in view
        pad = 0.14
        ll = [(p[0], p[1]) for p in pts]
        for a, b in zip(ll, ll[1:]):
            if a not in [(p[0], p[1]) for p in near] or b not in [(p[0], p[1]) for p in near]: continue
            for lo, la in road(a, b, size) or []:
                lat0, lat1, lon0, lon1 = min(lat0, la), max(lat1, la), min(lon0, lo), max(lon1, lo)
    AR = W / H
    best = 4
    for z in range(4, 18):
        x0, y1_ = world(lat0, lon0, z); x1, y0_ = world(lat1, lon1, z)
        w, h = (x1 - x0) * (1 + 2 * pad), (y1_ - y0_) * (1 + 2 * pad)
        w2, h2 = max(w, h * AR), max(h, w / AR)
        if w2 <= W * 0.9 and h2 <= H * 0.9 and w2 >= 120:
            best = z
    z = best
    x0, y1_ = world(lat0, lon0, z); x1, y0_ = world(lat1, lon1, z)
    cx, cy = (x0 + x1) / 2, (y0_ + y1_) / 2
    w, h = (x1 - x0) * (1 + 2 * pad), (y1_ - y0_) * (1 + 2 * pad)
    w = max(w, h * AR, 90); h = w / AR
    # scale so the world window fills the canvas
    sc = W / w
    left, top = cx - w / 2, cy - h / 2
    la_n, lo_w = unworld(left, top, z); la_s, lo_e = unworld(left + w, top + h, z)
    span_km = km((la_n, lo_w), (la_n, lo_e))
    d = 0.01
    key = "%s-d%d" % (slug, di + 1)
    if size: key += "-" + hashlib.md5(("%.4f,%.4f,%.4f,%.4f" % (la_s, lo_w, la_n, lo_e)).encode()).hexdigest()[:8]
    base = os.path.join(CACHE, "ovp-%s-d%d.json" % (slug, di + 1))
    # most tall maps sit inside their day's 16:10 area, so that download is reused when it covers them
    a_s, a_w, a_n, a_e = standard_area(near)
    covered = la_s >= a_s - 0.012 and lo_w >= a_w - 0.012 and la_n <= a_n + 0.012 and lo_e <= a_e + 0.012
    if size and os.path.exists(base) and not os.path.exists(os.path.join(CACHE, "ovp-%s.json" % key)) and covered:
        j = json.load(open(base))
    else:
        j = overpass(key, la_s - d, lo_w - d, la_n + d, lo_e + d, span_km)

    def P(lat, lon):
        x, y = world(lat, lon, z)
        return ((x - left) * sc * SS, (y - top) * sc * SS)
    kpx = W / 1000.0 * SS * 4.5          # px per "map mm" unit used for line widths
    img = Image.new("RGB", (W * SS, H * SS), BG)
    dr = ImageDraw.Draw(img)

    coast, roads, rails, lakes, places, rivers, peaks = [], {}, [], [], [], [], []
    for e in j.get("elements", []):
        t = e.get("tags", {})
        if e["type"] == "node" and t.get("natural") == "peak":
            if all(ord(c) < 0x250 for c in t.get("name:en") or t["name"]):  # the map font has no Indian scripts
                peaks.append((t.get("name:en") or t["name"], e["lat"], e["lon"]))
        elif e["type"] == "node" and t.get("name") and all(ord(c) < 0x250 for c in t.get("name:en") or t["name"]):
            places.append((t.get("place"), t.get("name:en") or t["name"], e["lat"], e["lon"]))
        elif e["type"] == "way" and e.get("geometry"):
            line = [P(p["lat"], p["lon"]) for p in e["geometry"]]
            if t.get("natural") == "coastline": coast.append(line)
            elif t.get("natural") == "water": lakes.append(line)
            elif t.get("waterway"): rivers.append(line)
            elif t.get("railway"): rails.append(line)
            elif t.get("highway"): roads.setdefault(t["highway"].replace("_link", ""), []).append(line)

    # sea: grow sea and land outwards together from the two sides of every coastline (OpenStreetMap keeps the sea on
    # the right), so a gap in the coastline cannot flood the land
    if coast:
        q = 4                                  # work on a grid this many times coarser
        gw, gh = img.size[0] // q, img.size[1] // q
        grid = Image.new("L", (gw, gh), 0)
        gd = ImageDraw.Draw(grid)
        for line in coast:
            if len(line) > 1: gd.line([(x / q, y / q) for x, y in line], fill=255, width=1)
        cell = bytearray(grid.tobytes())
        queue = collections.deque()
        for line in coast:
            xs, ys = [c[0] for c in line], [c[1] for c in line]
            islet = line[0] == line[-1] and max(max(xs) - min(xs), max(ys) - min(ys)) < 0.06 * W * SS       # a tiny island
            for (xa, ya), (xb, yb) in zip(line, line[1:]):
                dx, dy = xb - xa, yb - ya; dd = math.hypot(dx, dy)
                if not dd: continue
                steps = min(int(dd / 8) + 1, 4000)
                for k in range(steps):
                    mx, my = xa + dx * (k + 0.5) / steps, ya + dy * (k + 0.5) / steps
                    for side, mark in ((-1, 128),) if islet else ((-1, 128), (1, 64)):
                        gx, gy = int((mx + side * dy / dd * 2 * q) // q), int((my - side * dx / dd * 2 * q) // q)
                        if 0 <= gx < gw and 0 <= gy < gh and cell[gy * gw + gx] == 0:
                            cell[gy * gw + gx] = mark; queue.append((gx, gy))
        while queue:
            gx, gy = queue.popleft(); mark = cell[gy * gw + gx]
            for nx, ny in ((gx + 1, gy), (gx - 1, gy), (gx, gy + 1), (gx, gy - 1)):
                if 0 <= nx < gw and 0 <= ny < gh and cell[ny * gw + nx] == 0:
                    cell[ny * gw + nx] = mark; queue.append((nx, ny))
        sea = Image.frombytes("L", (gw, gh), bytes(cell)).point(lambda v: 255 if v == 128 else 0)
        # away from the coast, thin stray strips (from piers and river mouths) take the colour around them
        near_coast = grid.filter(ImageFilter.BoxBlur(9)).point(lambda v: 255 if v else 0)
        sea = Image.composite(sea, sea.filter(ImageFilter.BoxBlur(30)).point(lambda v: 255 if v > 127 else 0), near_coast)
        sea = sea.filter(ImageFilter.MaxFilter(3)).resize(img.size, Image.BICUBIC).point(lambda v: 255 if v > 127 else 0)
        img.paste(Image.new("RGB", img.size, SEA), mask=sea)
        dr = ImageDraw.Draw(img)
        for line in coast:
            if len(line) > 1: dr.line(line, fill=SEA_LINE, width=max(2, int(0.35 * kpx)), joint="curve")
    for line in lakes:
        if len(line) > 2: dr.polygon(line, fill=LAKE)
    for line in rivers:
        if len(line) > 1: dr.line(line, fill=(158, 200, 226), width=max(3, int(0.6 * kpx)), joint="curve")
    for line in rails:
        if len(line) > 1: dr.line(line, fill=(190, 186, 176), width=max(2, int(0.35 * kpx)))
    for casing in (True, False):
        for hw in ORDER:
            for line in roads.get(hw, []):
                if len(line) < 2: continue
                wpx = ROAD_W[hw] * kpx
                if casing: dr.line(line, fill=(185, 179, 163), width=max(2, int(wpx + 0.35 * kpx)), joint="curve")
                else: dr.line(line, fill=ROAD_C[hw], width=max(1, int(wpx)), joint="curve")

    # place labels (skip any that touch a stop)
    f_pl = font(int(20 * SS))
    pin_px = [P(p[0], p[1]) for p in pts]
    pin_at = spread(pin_px, 19 * SS, W * SS, H * SS) if size else pin_px
    rank = {"city": 0, "town": 1, "suburb": 2, "village": 3, "hamlet": 4}
    taken = []
    for kind, name, la, lo in sorted(places, key=lambda p: rank.get(p[0], 9)):
        x, y = P(la, lo)
        if not (0 <= x < img.size[0] and 0 <= y < img.size[1]): continue
        tw = dr.textlength(name, font=f_pl)
        box = (x - tw / 2, y - 12 * SS, x + tw / 2, y + 12 * SS)
        if any(not (box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3]) for b in taken): continue
        if any(box[0] - 30 < px < box[2] + 30 and box[1] - 30 < py < box[3] + 30 for px, py in pin_px + pin_at): continue
        dr.text((x, y), name, font=f_pl, fill=(150, 142, 124), anchor="mm", stroke_width=3 * SS, stroke_fill=BG)
        taken.append(box)

    f_pk = font(int(17 * SS))
    for name, la, lo in peaks[:25]:
        x, y = P(la, lo)
        if not (0 <= x < img.size[0] and 0 <= y < img.size[1]): continue
        t = 9 * SS
        dr.polygon([(x, y - t), (x - t, y + t * 0.7), (x + t, y + t * 0.7)], fill=(150, 142, 124))
        dr.text((x, y + t * 0.7 + 4 * SS), name, font=f_pk, fill=(120, 112, 96), anchor="mt", stroke_width=3 * SS, stroke_fill=BG)

    # route
    ll = [(p[0], p[1]) for p in pts]
    for a, b in zip(ll, ll[1:]) if day.get("lines", True) else []:      # lines: false = pins only
        geom = road(a, b, size)
        if geom:
            line = [P(c[1], c[0]) for c in geom]
            far = max(math.hypot(P(*a)[0] - line[0][0], P(*a)[1] - line[0][1]), math.hypot(P(*b)[0] - line[-1][0], P(*b)[1] - line[-1][1]))
            if far > 0.12 * W * SS:      # the stop is nowhere near a road (a trek, say): do not pretend there is a road route
                geom = None
        if geom:
            for pin, end in ((P(*a), line[0]), (P(*b), line[-1])):
                if math.hypot(pin[0] - end[0], pin[1] - end[1]) > 6 * SS:
                    dr.line([pin, end], fill=ROUTE, width=int(0.3 * kpx))
            dr.line(line, fill=(255, 255, 255), width=int(1.15 * kpx), joint="curve")
            dr.line(line, fill=ROUTE, width=int(0.75 * kpx), joint="curve")
        else:
            xa, ya = P(*a); xb, yb = P(*b)
            n = max(2, int(math.hypot(xb - xa, yb - ya) / (14 * SS)))
            for i in range(0, n, 2):
                dr.line([(xa + (xb - xa) * i / n, ya + (yb - ya) * i / n), (xa + (xb - xa) * (i + 1) / n, ya + (yb - ya) * (i + 1) / n)], fill=ROUTE, width=int(0.75 * kpx))

    # pins
    f_pin = font(int(22 * SS))
    r = 19 * SS
    for (x, y), (tx, ty) in zip(pin_at, pin_px):
        if math.hypot(x - tx, y - ty) > 0.6 * r:      # a moved pin keeps a thin line to its real place
            dr.line([(x, y), (tx, ty)], fill=PIN, width=2 * SS)
            dr.ellipse((tx - 4 * SS, ty - 4 * SS, tx + 4 * SS, ty + 4 * SS), fill=PIN)
    for i, (x, y) in enumerate(pin_at):
        dr.ellipse((x - r - 3, y - r - 3, x + r + 3, y + r + 3), fill=(255, 255, 255))
        dr.ellipse((x - r, y - r, x + r, y + r), fill=PIN)
        dr.text((x, y), str(nums[i]), font=f_pin, fill=(255, 255, 255), anchor="mm")

    # scale bar and attribution
    mpp = 156543.03392 * math.cos(math.radians((la_n + la_s) / 2)) / (2 ** z) / sc
    target = mpp * 300 / SS / SS * SS  # metres across ~300 output px
    target_m = mpp * 300
    nice = [100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000, 100000]
    bar_m = max([n for n in nice if n <= target_m] or [100])
    bar_px = bar_m / mpp * SS
    f_sb = font(int(18 * SS))
    x, y = 24 * SS, (H - 36) * SS
    dr.line([(x, y), (x + bar_px, y)], fill=(0, 0, 0), width=4 * SS)
    dr.text((x + bar_px + 10 * SS, y), ("%d km" % (bar_m // 1000)) if bar_m >= 1000 else ("%d m" % bar_m), font=f_sb, fill=(0, 0, 0), anchor="lm")
    f_at = font(int(14 * SS), bold=False)
    dr.text(((W - 14) * SS, (H - 12) * SS), "Map data \u00a9 OpenStreetMap contributors (ODbL)", font=f_at, fill=(70, 70, 70), anchor="rs")
    return img.resize((W, H), Image.LANCZOS)


def front(path):
    s = open(path, encoding="utf-8").read()
    return yaml.safe_load(s.split("---")[1])


def main(argv):
    only = set(argv)
    sizes = json.load(open(os.path.join(ROOT, "_data", "map_sizes.json")))
    for fn in sorted(os.listdir(os.path.join(ROOT, "_trips"))):
        if not fn.endswith(".md"): continue
        slug = fn[:-3]
        if only - {"--tall"} and slug not in only: continue
        fm = front(os.path.join(ROOT, "_trips", fn))
        days = fm.get("days") or []
        if not days: continue
        out = os.path.join(ROOT, "assets", "images", slug, "maps")
        os.makedirs(out, exist_ok=True)
        for i, day in enumerate(days):
            size = (sizes.get(slug) or [None] * len(days))[i]
            if "--tall" in only and not size: continue
            try:
                img = render(slug, i, day, size)
            except RuntimeError as e:
                print("SKIPPED", slug, "day", i + 1, e, flush=True)
                continue
            if img is None: continue
            img.save(os.path.join(out, "day-%d.webp" % (i + 1)), "WEBP", quality=84, method=6)
            print("wrote", slug, "day", i + 1, flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
