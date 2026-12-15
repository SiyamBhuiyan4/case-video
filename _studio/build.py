#!/usr/bin/env python3
"""build.py <case_folder> <script_name> [stills]  -> <case_folder>/<name>_vN.mp4  (run voice.py first)
stills: only draws a few frames per line into video/stills/ to check the look."""
import json, math, subprocess, sys, tempfile, threading, shutil, time, wave
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import numpy as np
STUDIO = Path(__file__).resolve().parent
ROOT = STUDIO.parent
CASE = ROOT / sys.argv[1]; NAME = sys.argv[2]; STILLS = sys.argv[3:] == ["stills"]
V = CASE / "video"; NUM = CASE.name[:3]; SR, FPS, LEAD, TAIL = 24000, 30, 0.4, 2.6
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
T = json.loads((V / f"{NAME}.times.json").read_text())
ep = {"lines": [0.0] + [round(s + LEAD, 2) for s in T["starts"][1:]], "t_end": round(T["end"] + LEAD + TAIL, 2)}
(V / f"{NAME}.ep.json").write_text(json.dumps(ep))
tmp = Path(tempfile.mkdtemp(prefix="render_")); frames = V / "stills" if STILLS else tmp / "frames"; frames.mkdir(exist_ok=True)
done, errors, typed = threading.Event(), [], []

class H(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("Content-Length", "0")))
        if self.path.startswith("/frame/"):
            (frames / f"frame_{int(self.path[7:]):05d}.jpg").write_bytes(body)
        elif self.path == "/typed":
            typed.extend(json.loads(body))
        else:
            if self.path == "/error": errors.append(body.decode(errors="replace"))
            done.set()
        self.send_response(200); self.end_headers()

srv = ThreadingHTTPServer(("127.0.0.1", 0), partial(H, directory=str(ROOT)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{srv.server_address[1]}/_studio/render.html?scene={NUM}&ep=../{CASE.name}/video/{NAME}.ep.json"
if STILLS:
    L = ep["lines"] + [ep["t_end"]]
    url += "&only=" + ",".join(f"{L[i] + (L[i+1] - L[i]) * 0.82:.2f}" for i in range(len(ep["lines"])))
start = time.time()
proc = subprocess.Popen([CHROME, "--headless=new", "--no-first-run", f"--user-data-dir={tmp}/profile", "--window-size=1920,1080", url],
                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    if not done.wait(timeout=14400) or errors:
        sys.exit(f"render failed: {errors[:1] or 'timeout'}")
finally:
    proc.terminate(); proc.wait(timeout=10); srv.shutdown()
print(f"frames drawn in {time.time() - start:.0f}s")
if STILLS:
    sys.exit(print("stills in", frames))

# ---------- sound: narration + a low drone, key clicks and stamp thuds, all synthesised ----------
with wave.open(str(V / f"{NAME}.wav")) as w:
    assert w.getframerate() == SR
    voice = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
total = int(ep["t_end"] * SR); mix = np.zeros(total); rng = np.random.default_rng(1)
t = np.arange(total) / SR
drone = sum(np.sin(2 * np.pi * f * t + p) * a for f, a, p in [(55, 1, 0), (55.4, .8, 1), (82.4, .45, 2), (110.3, .2, 3)])
mix += drone * (0.55 + 0.45 * np.sin(2 * np.pi * t / 11)) * np.minimum(1, t / 2) * np.minimum(1, (ep["t_end"] - t) / 2) * 420
def add(at, s):
    i = int(at * SR)
    if 0 <= i < total: j = min(total, i + len(s)); mix[i:j] += s[:j - i]
def hit(dur, noise, f, gain):
    u = np.arange(int(dur * SR)) / SR
    return (rng.standard_normal(len(u)) * noise + np.sin(2 * np.pi * f * u) * (1 - noise)) * np.exp(-6 * u / dur) * gain
for t0, n, cps, _ in typed:
    for c in range(0, n, 2): add(t0 + c / cps, hit(0.025, 0.8, 1800, 1100))
L = ep["lines"]
for at in [5.6, L[2] + 1.8, L[5] + 5.0, L[5] + 6.0]: add(at, hit(0.45, 0.15, 62, 9000))
for at in [L[5] + 2.9, L[5] + 3.35, L[5] + 3.7]: add(at, hit(0.3, 0.7, 90, 5200))
v = voice * (0.86 * 32767 / np.abs(voice).max()); i = int(LEAD * SR); mix[i:i + len(v)] += v[:total - i]
mix *= min(1, 0.97 * 32767 / np.abs(mix).max())
with wave.open(str(tmp / "mix.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(mix.astype(np.int16).tobytes())
enc = tmp / "encode"
subprocess.run(["swiftc", "-O", str(STUDIO / "encode_mp4.swift"), "-o", str(enc)], check=True)
out = next(p for n in range(1, 99) if not (p := CASE / f"{NAME}_v{n}.mp4").exists())
subprocess.run([str(enc), str(frames), str(FPS), str(tmp / "mix.wav"), str(out)], check=True)
shutil.rmtree(tmp, ignore_errors=True)
print(f"DONE in {time.time() - start:.0f}s: {out}")
