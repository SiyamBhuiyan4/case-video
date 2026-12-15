"""ocean.py : gives coastal map layers one smooth ocean colour (source imagery has blocky or blank water)."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
SEA = np.array([17, 34, 52])
COAST = ("base", "socal", "goleta", "ventura", "danapoint", "irvine")
for name in COAST:
    for f in Path(__file__).resolve().parent.joinpath("maps").glob(f"{name}*.jpg"):
        a = np.array(Image.open(f).convert("RGB"), int)
        r, g, b = a[..., 0], a[..., 1], a[..., 2]
        sea = (b > g + 3) & (b > r + 10) & (a.mean(axis=2) < 95)
        sea |= a.max(axis=2) < 14
        core = Image.fromarray((sea * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(9))
        near = np.array(core.resize((core.width // 8, core.height // 8)).filter(ImageFilter.MaxFilter(11)).resize(core.size)) > 100
        grey = Image.fromarray(a.mean(axis=2).astype(np.uint8))
        rough = np.array(Image.fromarray(np.abs(np.array(grey, float) - np.array(grey.filter(ImageFilter.BoxBlur(5)), float)).astype(np.uint8)).filter(ImageFilter.BoxBlur(6)), float)
        flat = (rough < 5) & (a.max(axis=2) - a.min(axis=2) < 50) & (a.mean(axis=2) > 55)
        water = (np.array(core) > 127) | (near & ((a.min(axis=2) > 175) & (a.max(axis=2) - a.min(axis=2) < 45) | flat))
        m = Image.fromarray((water * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(7)).filter(ImageFilter.GaussianBlur(2.5))
        m = np.array(m, float)[..., None] / 255
        Image.fromarray((a * (1 - m) + SEA * m).astype(np.uint8)).save(f, quality=90)
        print(f.name, f"{water.mean():.0%}")
