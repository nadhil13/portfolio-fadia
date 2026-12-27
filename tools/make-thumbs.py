"""Optional: rebuild the small image versions phones use.
Run from the project root after adding or replacing photos:  python3 tools/make-thumbs.py
Needs Pillow (pip install pillow). Images without small versions still work; they just load at full size."""
import json, os
from PIL import Image, ImageOps

ROOT, SKIP, WIDTHS = 'public/media', {'_sm', 'hero', 'ui'}, (200, 480, 960)
out = {}
for folder, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d not in SKIP]
    for name in sorted(files):
        if not name.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')):
            continue
        src = os.path.join(folder, name)
        im = ImageOps.exif_transpose(Image.open(src))
        rel = os.path.relpath(src, ROOT).replace(os.sep, '/')
        made = []
        for w in WIDTHS:
            if im.width <= w * 1.15:
                continue
            dst = f'{ROOT}/_sm/{w}/{os.path.splitext(rel)[0]}.webp'
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            small = im.convert('RGBA' if 'A' in im.getbands() else 'RGB').resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            small.save(dst, quality=78, method=6)
            made.append(w)
        if made:
            out[f'/media/{rel}'] = {'w': im.width, 'h': im.height, 'bytes': os.path.getsize(src), 'sizes': made}
json.dump(out, open('public/data/thumbs.json', 'w'), indent=1, sort_keys=True)
print(len(out), 'images')
