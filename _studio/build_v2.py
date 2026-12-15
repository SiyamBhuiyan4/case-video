#!/usr/bin/env python3
"""build_full.py <step> [chapter numbers]     steps: voice | stills | render | join
Full documentary for case 001. Each chapter has its own voice file and MP4, so a failed step only redoes that chapter."""
import json, math, shutil, subprocess, sys, tempfile, threading, time, wave
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import numpy as np
import story_001 as story
from story_001_extra import EXTRA
ORDER = [1, 2, 3, 4, 5, 6, 9, 7, 10, 8]
story.CHAPTERS = story.CHAPTERS + [EXTRA[9], EXTRA[10]]

STUDIO = Path(__file__).resolve().parent; ROOT = STUDIO.parent
CASE = ROOT / "001_USA_Zodiac_Killer"; V = CASE / "video"; FULL = V / "full"; FULL.mkdir(parents=True, exist_ok=True)
SR, FPS, LEAD = 24000, 30, 0.5
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
N = len(story.CHAPTERS)

def episode(c):
    T = json.loads((FULL / f"ch{c}.times.json").read_text())
    lines = [0.0] + [round(s + LEAD, 2) for s in T["starts"][1:]]
    scenes, i = [], 0
    for spec, ls in story.CHAPTERS[c - 1]:
        scenes.append({**spec, "from": i, "to": i + len(ls)}); i += len(ls)
    assert i == len(lines), f"chapter {c}: {i} lines in story, {len(lines)} timed (delete ch{c}.wav and run voice again)"
    return {"base": f"../{CASE.name}/video/", "images": story.IMAGES, "lines": lines, "scenes": scenes,
            "t_end": round(T["end"] + LEAD + (5.0 if c == ORDER[-1] else 0.9), 2)}

def voice(c):
    lines = [l for _, ls in story.CHAPTERS[c - 1] for l in ls]
    txt = FULL / f"ch{c}.txt"; new = "\n".join(lines) + "\n"
    if txt.exists() and txt.read_text() != new:
        (FULL / f"ch{c}.wav").unlink(missing_ok=True); (FULL / f"ch{c}.times.json").unlink(missing_ok=True)
    txt.write_text(new)
    if (FULL / f"ch{c}.times.json").exists(): return print(f"ch{c}: voice already there")
    subprocess.run([sys.executable, str(STUDIO / "voice.py"), str(FULL), f"ch{c}"], check=True)
    T = json.loads((FULL / f"ch{c}.times.json").read_text()); s = T["starts"] + [T["end"]]
    for i, l in enumerate(lines):           # flag lines whose length does not fit their word count
        pace = (s[i + 1] - s[i]) / max(3, len(l.split()))
        if not 0.2 < pace < 0.8: print(f"  CHECK ch{c} line {i}: {pace:.2f} s/word: {l[:60]}")

def draw(c, frames, only=None):
    ep = episode(c); (FULL / f"ch{c}.ep.json").write_text(json.dumps(ep))
    tmp = Path(tempfile.mkdtemp(prefix=f"chrome{c}_")); done, errors, sounds = threading.Event(), [], {}
    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
        def do_POST(self):
            body = self.rfile.read(int(self.headers.get("Content-Length", "0")))
            if self.path.startswith("/frame/"): (frames / f"frame_{int(self.path[7:]):05d}.jpg").write_bytes(body)
            elif self.path == "/sounds": sounds.update(json.loads(body))
            else:
                if self.path == "/error": errors.append(body.decode(errors="replace"))
                done.set()
            self.send_response(200); self.end_headers()
    srv = ThreadingHTTPServer(("127.0.0.1", 0), partial(H, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_address[1]}/_studio/render_full.html?ep=../{CASE.name}/video/full/ch{c}.ep.json"
    if only: url += "&only=" + ",".join(f"{t:.2f}" for t in only)
    proc = subprocess.Popen([CHROME, "--headless=new", "--no-first-run", f"--user-data-dir={tmp}", "--window-size=1920,1080", url],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        if not done.wait(timeout=7200) or errors: sys.exit(f"ch{c} render failed: {errors[:1] or 'timeout'}")
    finally:
        proc.terminate(); proc.wait(timeout=10); srv.shutdown(); shutil.rmtree(tmp, ignore_errors=True)
    return ep, sounds

def stills(c):
    ep = episode(c); L = ep["lines"]
    ends = [L[s["from"]] for s in ep["scenes"][1:]] + [ep["t_end"]]
    only = [L[s["from"]] + (e - L[s["from"]]) * 0.86 for s, e in zip(ep["scenes"], ends)]
    d = FULL / "stills" / f"ch{c}"; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    draw(c, d, only); print(f"ch{c}: {len(only)} stills")

def mix(c, ep, sounds, path):
    with wave.open(str(FULL / f"ch{c}.wav")) as w:
        assert w.getframerate() == SR
        voice = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
    total = int(ep["t_end"] * SR); m = np.zeros(total); rng = np.random.default_rng(c); t = np.arange(total) / SR
    def add(at, s):
        i = int(at * SR)
        if 0 <= i < total: j = min(total, i + len(s)); m[i:j] += s[:j - i]
    # music bed: a low chord that changes slowly, plus a soft pulse; all synthesised here
    for k, start in enumerate(np.arange(0, ep["t_end"], 12.0)):
        root = [55.0, 49.0, 43.65, 51.91][(k + c) % 4]
        u = np.arange(int(14 * SR)) / SR
        env = np.minimum(1, u / 3) * np.minimum(1, (14 - u) / 3)
        add(start, env * 300 * (np.sin(2 * np.pi * root * u) + 0.7 * np.sin(2 * np.pi * root * 1.004 * u) + 0.4 * np.sin(2 * np.pi * root * 1.5 * u) + 0.18 * np.sin(2 * np.pi * root * 2.4 * u)))
    u = np.arange(int(0.4 * SR)) / SR; pulse = np.sin(2 * np.pi * 48 * u) * np.exp(-11 * u) * 900
    for at in np.arange(1.0, ep["t_end"] - 1, 1.6): add(at, pulse)
    m *= np.minimum(1, t / 1.5) * np.minimum(1, (ep["t_end"] - t) / 1.5)
    def hit(dur, noise, f, gain):
        u = np.arange(int(dur * SR)) / SR
        return (rng.standard_normal(len(u)) * noise + np.sin(2 * np.pi * f * u) * (1 - noise)) * np.exp(-6 * u / dur) * gain
    for t0, n, cps in sounds["typed"]:
        for k in range(0, n, 3): add(t0 + k / cps, hit(0.022, 0.8, 1800, 700))
    for at in sounds["hits"]: add(at, hit(0.45, 0.15, 62, 8000))
    for s in ep["scenes"][1:]:                       # a soft whoosh into each new scene
        u = np.arange(int(0.5 * SR)) / SR
        add(ep["lines"][s["from"]] - 0.25, np.convolve(rng.standard_normal(len(u)), np.ones(24) / 24, "same") * np.sin(np.pi * u / 0.5) ** 2 * 1500)
    v = voice * (0.84 * 32767 / np.percentile(np.abs(voice), 99.9)); i = int(LEAD * SR); m[i:i + len(v)] += v[:total - i]
    m = np.clip(m, -32000, 32000)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(m.astype(np.int16).tobytes())

def render(c):
    out = FULL / f"ch{c}.mp4"; t0 = time.time()
    tmp = Path(tempfile.mkdtemp(prefix=f"frames{c}_")); frames = tmp / "frames"; frames.mkdir()
    ep, sounds = draw(c, frames)
    mix(c, ep, sounds, tmp / "mix.wav")
    subprocess.run([str(STUDIO / "bin" / "encode"), str(frames), str(FPS), str(tmp / "mix.wav"), str(out)], check=True, stdout=subprocess.DEVNULL)
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"ch{c}: {ep['t_end']:.0f}s of video in {time.time() - t0:.0f}s", flush=True)

def join():
    out = CASE / "Zodiac_Killer_full_documentary.mp4"
    parts = [str(FULL / f"ch{c}.mp4") for c in ORDER]
    subprocess.run([str(STUDIO / "bin" / "join"), str(out), *parts], check=True)

step = sys.argv[1]
if step == "join": join()
else:
    for c in [int(a) for a in sys.argv[2:]] or range(1, N + 1):
        {"voice": voice, "stills": stills, "render": render}[step](c)
