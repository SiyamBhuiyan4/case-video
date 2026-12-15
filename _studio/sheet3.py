"""sheet3.py <stills folder> <out.jpg> [columns] : contact sheet of preview stills."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
files = sorted(Path(sys.argv[1]).glob("*.jpg")); cols = int(sys.argv[3]) if len(sys.argv) > 3 else 3
W, H = 640, 360; out = Image.new("RGB", (cols * W, (len(files) + cols - 1) // cols * H))
for i, f in enumerate(files):
    im = Image.open(f).resize((W, H)); ImageDraw.Draw(im).text((6, 6), str(i), fill=(255, 255, 0))
    out.paste(im, (i % cols * W, i // cols * H))
out.save(sys.argv[2], quality=85)
