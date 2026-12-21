#!/usr/bin/env python3
"""checkvoice.py <case> [chapter ...]  -> transcribes each video/full/chN.wav with a Gemini text model and compares it with chN.txt.
A TTS model can stop early and still report success; this catches that. With a call scene it also asks whether the call lines
sound like a second voice on a telephone. Model: CHECK_MODEL (default gemini-3-flash-preview). Goes through the Gemini Key Hub."""
import base64, io, json, os, re, ssl, sys, time, urllib.error, urllib.request, wave
from pathlib import Path
import numpy as np
import functools
print = functools.partial(print, flush=True)

ROOT = Path(__file__).resolve().parent.parent
CASE = next(ROOT.glob(f"{sys.argv[1]}_*")); FULL = CASE / "video" / "full"
MODEL = os.environ.get("CHECK_MODEL", "gemini-3-flash-preview")
KEY = (Path.home() / ".gemini_hub_cloud" / "HUB_KEY.txt").read_text().strip()
HUB = os.environ.get("GEMINI_HUB_URL", "https://gemini-key-hub.vercel.app")
PIECE = 90   # seconds of audio per request: a 90 s 16 kHz piece stays under the hub's 4.4 MB request limit

def ask(wav_bytes, prompt):
    body = {"contents": [{"parts": [{"inlineData": {"mimeType": "audio/wav", "data": base64.b64encode(wav_bytes).decode()}}, {"text": prompt}]}]}
    req = urllib.request.Request(f"{HUB}/v1beta/models/{MODEL}:generateContent", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", "x-goog-api-key": KEY})
    for attempt in range(5):                                      # busy (503) or rate limited (429): wait and try again
        try:
            res = json.load(urllib.request.urlopen(req, timeout=300, context=ssl.create_default_context(cafile="/etc/ssl/cert.pem"))); break
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 503) or attempt == 4: raise
            time.sleep(30 * (attempt + 1))
        except (TimeoutError, urllib.error.URLError):
            if attempt == 4: raise
            time.sleep(30)
    return "".join(p.get("text", "") for p in res["candidates"][0]["content"]["parts"])

def small(path, a=None, b=None):
    """16 kHz mono copy (smaller upload), optionally only seconds a..b."""
    with wave.open(str(path)) as w:
        sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
    if a is not None: x = x[int(a * sr):int(b * sr)]
    n = int(len(x) * 16000 / sr); y = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(16000); w.writeframes(np.clip(y, -32767, 32767).astype(np.int16).tobytes())
    return buf.getvalue()

words = lambda s: re.findall(r"[a-z0-9]+", s.lower().replace("’", "'").replace("'", ""))
chapters = sys.argv[2:] or sorted(p.stem[2:] for p in FULL.glob("ch*.txt"))
bad = 0
for c in chapters:
    txt, wav = FULL / f"ch{c}.txt", FULL / f"ch{c}.wav"
    if not wav.exists(): print(f"ch{c}: no voice yet"); continue
    with wave.open(str(wav)) as w: length = w.getnframes() / w.getframerate()
    got = []                                                      # long chapters go in 90 s pieces; the transcripts are joined
    for a in np.arange(0, length, PIECE):
        got += words(ask(small(wav, a, min(length, a + PIECE)), "Transcribe this speech exactly, word for word. Output only the words."))
    want = words(txt.read_text())
    tail = want[-12:]; heard_end = sum(w in got[-40:] for w in tail) / len(tail)
    cover = sum(1 for w in set(want) if w in set(got)) / max(1, len(set(want)))
    ok = heard_end > 0.6 and cover > 0.9
    bad += not ok
    print(f"ch{c}: {'OK ' if ok else 'BAD'} words {len(got)}/{len(want)}, vocabulary heard {cover:.0%}, last line heard {heard_end:.0%}")
    calls = FULL / f"ch{c}.calls.json"
    if calls.exists():
        T = json.loads((FULL / f"ch{c}.times.json").read_text()); s = T["starts"] + [T["end"]]
        for i in json.loads(calls.read_text()):
            a, b = max(0, s[i] - 4), min(s[-1], s[i + 1] + 1)
            print(f"  call line {i}:", ask(small(wav, a, b), "This clip has a narrator, then a short quote. Answer in one line: is the quote spoken "
                                             "by a different voice than the narrator, and does it sound like it is heard through a telephone? "
                                             "Then give the quote's words.").strip().replace("\n", " "))
sys.exit(1 if bad else 0)
