"""peek.py <case> out.jpg chapter:scene:offset ...   (offset in seconds; "s0.08" = just after the first shot; "t0.25" = into the transition)"""
import sys, shutil
from pathlib import Path
from PIL import Image, ImageDraw
num, out, specs = sys.argv[1], sys.argv[2], sys.argv[3:]
sys.argv = ["build2.py", num, "none"]
exec(open(Path(__file__).with_name("build2.py")).read().split('if STEP == "join"')[0])
cells = []
for c in sorted({int(s.split(":")[0]) for s in specs}):
    ep = episode(c); L = ep["lines"]; mine = [s.split(":") for s in specs if int(s.split(":")[0]) == c]; times = []
    for _, i, o in mine:
        sc = ep["scenes"][int(i)]; t0 = L[sc["from"]]
        if o[0] == "s": line, off = sc["shots"][0]; t = (L[sc["from"] + line] + 0.2) + off + float(o[1:])
        elif o[0] == "t": t = t0 + float(o[1:])
        else: t = t0 + float(o)
        times.append(t)
    order = sorted(range(len(times)), key=lambda k: times[k])
    d = FULL / "peek"; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    draw(c, d, [times[k] for k in order])
    for n, k in enumerate(order): cells.append((":".join(mine[k]), Image.open(d / f"frame_{n:05d}.jpg").convert("RGB").resize((636, 358))))
    shutil.rmtree(d)
S = Image.new("RGB", (1920, (len(cells) + 2) // 3 * 360), "white")
for i, (lab, im) in enumerate(cells):
    ImageDraw.Draw(im).text((4, 340), lab, fill="yellow"); S.paste(im, ((i % 3) * 640, (i // 3) * 360))
S.save(out)
