"""sheet2.py <case number> out.jpg chapter...  -> contact sheet of stills"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
F = next(Path(__file__).resolve().parent.parent.glob(sys.argv[1] + "_*")) / "video/full/stills"
fs = [(c, f) for c in sys.argv[3:] for f in sorted((F / f"ch{c}").glob("frame_*.jpg"))]
sheet = Image.new("RGB", (1920, (len(fs) + 2) // 3 * 360), "white")
for i, (c, f) in enumerate(fs):
    im = Image.open(f).resize((636, 358)); d = ImageDraw.Draw(im); d.rectangle([0, 0, 60, 18], fill="black"); d.text((4, 3), f"{c}-{int(f.stem[6:])}", fill="yellow")
    sheet.paste(im, ((i % 3) * 640, (i // 3) * 360))
sheet.save(sys.argv[2])
