#!/usr/bin/env python3
"""render_all.py [case numbers...]   Renders every missing chapter of cases 001-005 in the NEW style, then joins each case.
Safe to stop and start again: a chapter is skipped only if v3/chN.mp4 was made by the same code, story, depth maps and sounds
(v3/chN.version); after a code update every chapter is rendered again automatically. Use --stills to only check stills first.
--2d renders the 2D version (flat photos, no depth layers) into video/v3_2d and <name>_2D.mp4; it never touches the 2.5D files."""
import subprocess, sys, importlib, hashlib, os
from pathlib import Path
S = Path(__file__).resolve().parent; ROOT = S.parent
PACK = not any(ROOT.glob("00[1-5]_*"))      # True when this _studio sits inside one case folder
args = [a for a in sys.argv[1:] if not a.startswith("--")] or ([ROOT.name[:3]] if ROOT.name[:3].isdigit() else []); stills = "--stills" in sys.argv
flat = "--2d" in sys.argv; SUB = "v3_2d" if flat else "v3"
if flat: os.environ["FLAT"] = "1"           # build3.py reads it (the child processes inherit it)
only = next((set(int(x) for x in a.split("=")[1].split(",")) for a in sys.argv if a.startswith("--chapters=")), None)   # e.g. --chapters=4,5 : render just those, no join
sys.path.insert(0, str(S))
def version(num, case):
    h = hashlib.sha1(SUB.encode())
    for f in ["engine6.js", "render6.html", "build2.py", "build3.py", "hooks3.py", f"story_{num}.py"] + (["story_001_extra.py"] if num == "001" else []):
        h.update((S / f).read_bytes())
    for d in (case / "video" / "depth", case / "video" / "sfx", S / "sfx"):
        for f in sorted(d.glob("*")) if d.exists() else []: h.update(f"{f.name}:{f.stat().st_size}".encode())
    return h.hexdigest()[:16]

for num in args or ["001", "002", "003", "004", "005"]:
    case = ROOT if PACK else next(ROOT.glob(f"{num}_*")); _m = importlib.import_module(f"story_{num}"); n = len(getattr(_m, "ORDER", _m.CHAPTERS)); v3 = case / "video" / SUB; v3.mkdir(parents=True, exist_ok=True)
    if stills:
        subprocess.run([sys.executable, str(S / "build3.py"), num, "stills"], check=True, cwd=S); continue
    ver = version(num, case)
    for c in (sorted(only) if only else range(1, n + 1)):
        mark = v3 / f"ch{c}.version"
        if (v3 / f"ch{c}.mp4").exists() and mark.exists() and mark.read_text().strip() == ver: print(f"{num} ch{c}: already rendered with this version, skipping", flush=True); continue
        print(f"{num} ch{c}: rendering...", flush=True)
        if subprocess.run([sys.executable, str(S / "build3.py"), num, "render", str(c)], cwd=S).returncode:
            print(f"{num} ch{c}: failed once, trying again", flush=True)
            subprocess.run([sys.executable, str(S / "build3.py"), num, "render", str(c)], check=True, cwd=S)
        mark.write_text(ver + "\n")
    if only: print("chapters done; join is skipped (only some chapters)"); continue
    out = case / importlib.import_module(f"story_{num}").OUT
    if flat: out = out.with_name(out.stem + "_2D.mp4")
    old = out.with_name(out.stem + "_OLD_STYLE.mp4")
    if not flat and out.exists() and not old.exists(): out.rename(old)          # keep the old-style video, never overwrite it
    print(f"{num}: joining -> {out.name}", flush=True)
    subprocess.run([sys.executable, str(S / "build3.py"), num, "join"], check=True, cwd=S)
    import json
    exp = sum(json.loads(p.read_text())["t_end"] for p in sorted((case / "video" / SUB).glob("ch*.ep.json")))
    r = subprocess.run([sys.executable, str(S / "verify.py"), str(out), "--expect", f"{exp:.2f}"])      # checks the finished video so nobody has to watch it
    print(f"{num}: VERIFY {'OK' if r.returncode == 0 else 'FAILED, read the problems above and fix them'}", flush=True)
