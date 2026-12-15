#!/usr/bin/env python3
"""voice.py <video_dir> <script_name>  -> <name>.wav and <name>.times.json. Keeps what already exists."""
import base64, json, os, ssl, sys, time, urllib.request, wave
from pathlib import Path
import numpy as np
D, NAME = Path(sys.argv[1]), sys.argv[2]
LINES = [l.strip() for l in (D / f"{NAME}.txt").read_text().split("\n") if l.strip()]
WAV, TIMES = D / f"{NAME}.wav", D / f"{NAME}.times.json"

def gemini(model, body, soft=False):
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": (Path.home() / ".gemini_tts_key").read_text().strip()})
    for attempt in range(3):
        try:
            res = json.load(urllib.request.urlopen(req, timeout=420, context=ssl.create_default_context(cafile="/etc/ssl/cert.pem")))
            break
        except urllib.error.HTTPError as e:
            if soft and (e.code != 503 or attempt == 1): raise OSError(f"{model} answered {e.code}")
            if e.code < 500 or attempt == 2: sys.exit(f"{e.code} {e.read().decode()[:900]}")
        except (TimeoutError, urllib.error.URLError) as e:
            if soft and attempt == 1: raise OSError(f"{model}: {e}")
            if attempt == 2: sys.exit(f"network: {e}")
        print("  retrying", model); time.sleep(20)
    if "content" not in res.get("candidates", [{}])[0]: sys.exit("no audio: " + json.dumps(res)[:700])
    return res["candidates"][0]["content"]["parts"]

if not WAV.exists():
    parts = gemini(os.environ.get("TTS_MODEL", "gemini-3.8-flash-tts"), {"contents": [{"parts": [{"text": "\n".join(LINES)}]}], "generationConfig": {
        "responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Charon"}}}}})
    audio = base64.b64decode(next(p["inlineData"] for p in parts if "inlineData" in p)["data"])
    if audio[:4] == b"RIFF":
        WAV.write_bytes(audio)
    else:
        with wave.open(str(WAV), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(audio)

with wave.open(str(WAV)) as w:
    sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
print(f"voice: {len(x) / sr:.1f}s")
sys.path.insert(0, str(Path(__file__).resolve().parent))
from align import align
starts, end = align(WAV, LINES)
assert len(starts) == len(LINES) and all(b > a for a, b in zip(starts, starts[1:])), starts
TIMES.write_text(json.dumps({"starts": starts, "end": end}))
print(starts)
