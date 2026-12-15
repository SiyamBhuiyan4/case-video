"""Enlarges the case pictures the renderer uses. Real faces from the sources are kept (user's rule)."""
from pathlib import Path
from PIL import Image
CASE = Path(__file__).resolve().parent.parent / "001_USA_Zodiac_Killer"
OUT = CASE / "video" / "assets"; OUT.mkdir(parents=True, exist_ok=True)
for f in sorted((CASE / "media").iterdir()):
    key = f.name[:2]
    if not key.isdigit() or key == "09": continue          # 09 is "Fair use": skipped
    im = Image.open(f).convert("RGB")
    k = 1600 / max(im.size)
    if k > 1: im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    im.save(OUT / f"{key}.jpg", quality=93)
