#!/usr/bin/env python3
"""mkcredits.py <nnn> : writes <case>/credits_for_description.txt, listing only the pictures the story really uses (extra/credits.txt rows + the media table of sources.md).
Run from _studio."""
import re, sys, importlib
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
nnn = sys.argv[1]; case = next(ROOT.glob(f"{nnn}_*")); st = importlib.import_module(f"story_{nnn}")
used = set()
for ch in st.CHAPTERS:
    for sp, _ in ch:
        for k in ("img", "bg"): used.add(sp.get(k))
        for k in sp.get("bgs", []) or []: used.add(k)
used |= set(getattr(st, "MONTAGE", [])); used.discard(None)
files = {Path(v).name for k, v in st.IMAGES.items() if k in used}
rows = []
cr = case / "video/extra/credits.txt"
if cr.exists():
    for line in cr.read_text().splitlines():
        p = [x.strip() for x in line.split("|")]
        if len(p) >= 5 and p[0] in files: rows.append(f"{p[1].replace('File:', '')} | {p[2]} | {p[3]} | {p[4]}")
src = case / "sources.md"
if src.exists():
    for line in src.read_text().splitlines():
        m = re.match(r"\|\s*`media/([^`]+)`\s*\|(.*?)\|[^|]*\|\s*([^|]+?)\s*\|\s*\[File Page\]\((https?://\S+?)\)\s*\|", line)
        if m and m.group(1) in files:
            title = re.sub(r"^File:", "", re.sub(r".*/wiki/", "", m.group(4)).replace("_", " ")); title = re.sub(r"%\w\w", "", title)
            rows.append(f"{title} | see file page | {m.group(3)} | {m.group(4)}")
out = ["Photos from Wikimedia Commons:"] + rows + ["", getattr(st, "CREDIT_TAIL", "").strip()]
(case / "credits_for_description.txt").write_text("\n".join(out) + "\n")
print(len(rows), "credit rows for", len(files), "picture files")
