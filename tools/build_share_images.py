"""Make the 1200x630 picture that WhatsApp and other apps show for a trip link: assets/images/<trip>/share.jpg
Uses the trip's card photo, or the source below. Kept under 200 KB, because WhatsApp skips heavy pictures.
Run: python3 tools/build_share_images.py [trip ...]      (no names: all trips)"""
import glob, io, os, sys
import yaml
from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# trip: (front matter key, crop position left to right, top to bottom), when the middle of the card is not the best part
PICK = {"amritsar": ("card", .5, 0), "barot": ("cover", .5, .5), "chandratal": ("cover", 1, .5), "hampta-pass": ("cover", .5, .5), "kashmir": ("card", .5, 0),
        "gokarna-murudeshwar": ("cover", .5, .5), "udupi": ("cover", .5, .5), "mangalore": ("cover", 0, .5),
        "mulki": ("cover", 0, .5), "naggar-jana": ("card", .5, 0)}

names = sys.argv[1:] or sorted(os.path.basename(f)[:-3] for f in glob.glob(ROOT + "/_trips/*.md"))
for t in names:
    d = yaml.safe_load(open(f"{ROOT}/_trips/{t}.md", encoding="utf-8").read().split("---\n")[1])
    key, x, y = PICK.get(t, ("card", .5, .5))
    img = ImageOps.exif_transpose(Image.open(ROOT + d[key])).convert("RGB")
    img = ImageOps.fit(img, (1200, 630), Image.LANCZOS, centering=(x, y))
    for q in range(86, 40, -4):
        b = io.BytesIO()
        img.save(b, "JPEG", quality=q, optimize=True, progressive=True)
        if b.tell() < 200_000:
            break
    open(f"{ROOT}/assets/images/{t}/share.jpg", "wb").write(b.getvalue())
    print(t, b.tell() // 1024, "KB, quality", q)
