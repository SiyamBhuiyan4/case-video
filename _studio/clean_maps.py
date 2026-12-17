"""clean_maps.py [names...]  writes maps/mask/<name>.png, a small black/white mask of the no-data parts of a satellite mosaic
(black, flat or smeared edge tiles). Style 2 maps use it to make those parts see-through. Run from _studio."""
import sys, json
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
M = Path(__file__).resolve().parent / "maps"; out = M / "mask"; out.mkdir(exist_ok=True); only = set(sys.argv[1:])
def box(a, k, axis):                       # running mean over k pixels along one axis
    c = np.cumsum(np.pad(a, [(k // 2 + 1, k - k // 2 - 1) if i == axis else (0, 0) for i in range(2)], mode="edge"), axis=axis)
    return (np.take(c, range(k, c.shape[axis]), axis=axis) - np.take(c, range(0, c.shape[axis] - k), axis=axis)) / k
idx = json.loads((M / "index.json").read_text()); n = 0
for place in [{"levels": [idx["base"]]}] + list(idx["places"].values()):
    for l in place["levels"]:
        if only and l["file"] not in only: continue
        f = M / l["file"]; im = np.asarray(Image.open(f).convert("RGB")).astype(np.float32); g = im.mean(2)
        dv = np.abs(np.diff(g, axis=0, prepend=g[:1])); dh = np.abs(np.diff(g, axis=1, prepend=g[:, :1]))
        V = box(box(dv, 31, 0), 31, 1); Hh = box(box(dh, 31, 0), 31, 1)   # average change up-down and left-right
        smear_v = (V < 0.45 * Hh) | ((box(dv, 40, 0) < 1.3) & (box(dh, 5, 1) > 1.5))   # far smoother down than across: a smeared edge tile
        smear_h = (Hh < 0.45 * V) | ((box(dh, 40, 1) < 1.3) & (box(dv, 5, 0) > 1.5))
        flat = (box(box(dv + dh, 15, 0), 15, 1) < 0.5)                 # one flat colour (no-data block)
        bad = (g < 14) | ((g < 40) & (box(box(dv + dh, 21, 0), 21, 1) < 1.2)) | smear_v | smear_h | flat
        m = Image.fromarray((~bad * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(6))
        m.resize((m.width // 4, m.height // 4), Image.BILINEAR).save(out / (f.stem + ".png"), optimize=True); n += 1
        print(f.name, f"{bad.mean()*100:.0f}% removed")
print(n, "masks written")
