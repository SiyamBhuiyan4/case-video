#!/usr/bin/env python3
"""render_all.py [case numbers...]   Renders every missing chapter of cases 001-005 in the NEW style, then joins each case.
Safe to stop and start again: a chapter that already has v3/chN.mp4 is skipped. Use --stills to only check stills first."""
import subprocess, sys, importlib
from pathlib import Path
S = Path(__file__).resolve().parent; ROOT = S.parent
PACK = not any(ROOT.glob("00[1-5]_*"))      # True when this _studio sits inside one case folder
args = [a for a in sys.argv[1:] if not a.startswith("--")] or ([ROOT.name[:3]] if ROOT.name[:3].isdigit() else []); stills = "--stills" in sys.argv
only = next((set(int(x) for x in a.split("=")[1].split(",")) for a in sys.argv if a.startswith("--chapters=")), None)   # e.g. --chapters=4,5 : render just those, no join
sys.path.insert(0, str(S))
for num in args or ["001", "002", "003", "004", "005"]:
    case = ROOT if PACK else next(ROOT.glob(f"{num}_*")); _m = importlib.import_module(f"story_{num}"); n = len(getattr(_m, "ORDER", _m.CHAPTERS)); v3 = case / "video" / "v3"
    if stills:
        subprocess.run([sys.executable, str(S / "build3.py"), num, "stills"], check=True, cwd=S); continue
    for c in (sorted(only) if only else range(1, n + 1)):
        if (v3 / f"ch{c}.mp4").exists(): print(f"{num} ch{c}: already rendered, skipping", flush=True); continue
        print(f"{num} ch{c}: rendering...", flush=True)
        subprocess.run([sys.executable, str(S / "build3.py"), num, "render", str(c)], check=True, cwd=S)
    if only: print("chapters done; join is skipped (only some chapters)"); continue
    out = case / importlib.import_module(f"story_{num}").OUT
    old = out.with_name(out.stem + "_OLD_STYLE.mp4")
    if out.exists() and not old.exists(): out.rename(old)          # keep the old-style video, never overwrite it
    print(f"{num}: joining -> {out.name}", flush=True)
    subprocess.run([sys.executable, str(S / "build3.py"), num, "join"], check=True, cwd=S)
    import json
    exp = sum(json.loads(p.read_text())["t_end"] for p in sorted((case / "video" / "v3").glob("ch*.ep.json")))
    r = subprocess.run([sys.executable, str(S / "verify.py"), str(out), "--expect", f"{exp:.2f}"])      # checks the finished video so nobody has to watch it
    print(f"{num}: VERIFY {'OK' if r.returncode == 0 else 'FAILED, read the problems above and fix them'}", flush=True)
