#!/usr/bin/env python3
"""Find openly licensed photos on Wikimedia Commons for a trip guide, and save one with its credit.

  python3 tools/guide_photos.py find <slug> <key> "<search words>"     (or "Category:Name")
        shows up to 8 photos and writes a contact sheet to .map-cache/photos/<slug>/<key>.png: look at it
  python3 tools/guide_photos.py use <slug> <key> <number> <file-name>
        saves assets/images/<slug>/<file-name>.jpg and .webp and adds the credit to _trips/<slug>.md

Only one search runs at a time on this computer, spaced out, because Commons blocks fast callers.
"""
import fcntl, html, json, os, re, subprocess, sys, time
from urllib.parse import urlsplit
import yaml
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, ".map-cache", "photos")
UA = "travel-train-guide/1.0"
FREE = re.compile(r"(CC BY(-SA)?( \d\.\d)?( [a-z]{2,5})?|CC0( 1\.0)?|Public domain)", re.I)
HOSTS = ("creativecommons.org", "www.creativecommons.org", "commons.wikimedia.org")


def plain(x):
    """Text from Commons is written by strangers: decode it first, then drop tags and any bracket left over."""
    for _ in range(3): x = html.unescape(x)
    return re.sub(r"\s+", " ", re.sub(r"[<>]", "", re.sub(r"<[^>]*>", "", x))).strip()


def link(u, other):
    """Only a normal web link to a site we expect, else the photo's own page on Commons."""
    for x in (u or "", other):
        x = "https:" + x if x.startswith("//") else x
        q = urlsplit(x)
        if q.scheme in ("http", "https") and q.netloc in HOSTS and not re.search(r"[\s\"'<>]", x): return x
    sys.exit("Unexpected link from Commons: %r" % other)


def curl(*a):
    return subprocess.run(["curl", "-sSL", "-m", "40", "-A", UA, *a], capture_output=True).stdout


def find(slug, key, q):
    d = os.path.join(BASE, slug); os.makedirs(d, exist_ok=True)
    gen = {"generator": "categorymembers", "gcmtype": "file", "gcmlimit": "20", "gcmtitle": q} if q.startswith("Category:") else {"generator": "search", "gsrnamespace": "6", "gsrlimit": "14", "gsrsearch": q + " filetype:bitmap"}
    par = dict(gen, action="query", format="json", prop="imageinfo", iiprop="url|extmetadata|size", iiurlwidth="960")
    args = ["-G", "https://commons.wikimedia.org/w/api.php"] + [x for k, v in par.items() for x in ("--data-urlencode", "%s=%s" % (k, v))]
    with open(os.path.join(BASE, "lock"), "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        for wait in (2, 6, 15):
            raw = curl(*args); time.sleep(wait)
            try: pages = json.loads(raw).get("query", {}).get("pages", {}); err = json.loads(raw).get("error")
            except ValueError: pages, err = {}, raw[:80]
            if not err: break
        else: sys.exit("Commons is busy: %s. Try again in a minute." % err)
        out = []
        for p in sorted(pages.values(), key=lambda p: p.get("index", 0)):
            i = p["imageinfo"][0]; m = i.get("extmetadata", {}); page = link(i["descriptionurl"].replace("'", "%27").replace('"', "%22"), "")
            t = lambda x: plain(str(m.get(x, {}).get("value", "")))
            if not FREE.fullmatch(t("LicenseShortName")) or i["width"] < 700: continue
            out.append({"title": plain(re.sub(r"\.\w+$", "", p["title"][5:])), "author": (t("Artist") or "Unknown")[:60], "license": t("LicenseShortName"), "license_url": link(m.get("LicenseUrl", {}).get("value"), page), "source": page, "thumb": i.get("thumburl") or i["url"], "size": [i["width"], i["height"]]})
        out = out[:8]
        for n, o in enumerate(out):
            open(os.path.join(d, "%s-%d.jpg" % (key, n)), "wb").write(curl(o["thumb"])); time.sleep(0.4)
    json.dump(out, open(os.path.join(d, key + ".json"), "w"), ensure_ascii=False)
    sheet = Image.new("RGB", (4 * 400, 2 * 320), "white"); dr = ImageDraw.Draw(sheet)
    for n, o in enumerate(out):
        try: im = Image.open(os.path.join(d, "%s-%d.jpg" % (key, n))).convert("RGB")
        except Exception: continue
        im.thumbnail((390, 295)); sheet.paste(im, (n % 4 * 400, n // 4 * 320)); dr.text((n % 4 * 400 + 4, n // 4 * 320 + 300), "%d  %s" % (n, o["title"][:50].encode("ascii", "replace").decode()), fill="black")
        print(n, o["title"][:70], "|", o["author"], "|", o["license"], o["size"])
    if out: path = os.path.join(d, key + ".png"); sheet.save(path); print("contact sheet:", path)
    else: print("nothing found: try other words or a Category:")


def use(slug, key, n, name):
    d = os.path.join(BASE, slug); o = json.load(open(os.path.join(d, key + ".json")))[int(n)]
    im = Image.open(os.path.join(d, "%s-%s.jpg" % (key, n))).convert("RGB")
    dst = os.path.join(ROOT, "assets", "images", slug, name)
    if os.path.exists(dst + ".jpg"): sys.exit(name + ".jpg already exists: pick another name")
    im.save(dst + ".jpg", "JPEG", quality=88); im.save(dst + ".webp", "WEBP", quality=80, method=6)
    p = os.path.join(ROOT, "_trips", slug + ".md"); s = open(p, encoding="utf-8").read()
    _, fm, body = s.split("---", 2)
    if o["source"] not in fm:
        j = lambda x: json.dumps(x, ensure_ascii=False)
        item = "  - title: %s\n    author: %s\n    license: %s\n    license_url: %s\n    source: %s\n" % (j(plain(o["title"])), j(plain(o["author"])), j(plain(o["license"])), j(link(o["license_url"], o["source"])), j(link(o["source"], "")))
        m = re.search(r"^credits:[^\n]*\n", fm, re.M)
        fm = fm[:m.end()].replace(m.group(0), "credits:\n") + item + fm[m.end():] if m else fm.rstrip("\n") + "\ncredits:\n" + item
        yaml.safe_load(fm)
        open(p, "w", encoding="utf-8").write("---" + fm + "---" + body)
    print("saved", name, im.size)


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 4 and a[0] == "find": find(*a[1:])
    elif len(a) == 5 and a[0] == "use": use(*a[1:])
    else: sys.exit(__doc__)
