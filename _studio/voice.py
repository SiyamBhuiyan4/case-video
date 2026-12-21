#!/usr/bin/env python3
"""voice.py <video_dir> <script_name>  -> <name>.wav and <name>.times.json. Keeps what already exists."""
import base64, json, os, ssl, sys, time, urllib.request, wave
from pathlib import Path
import numpy as np
D, NAME = Path(sys.argv[1]), sys.argv[2]
LINES = [l.strip() for l in (D / f"{NAME}.txt").read_text().split("\n") if l.strip()]
WAV, TIMES = D / f"{NAME}.wav", D / f"{NAME}.times.json"
CALLS = D / f"{NAME}.calls.json"   # indexes of lines heard as a phone call (a re-enactment in a second voice), written by build2.py
CALLERS = set(json.loads(CALLS.read_text())) if CALLS.exists() else set()

HUB = os.environ.get("GEMINI_HUB_URL", "https://gemini-key-hub.vercel.app")   # Gemini Key Hub: picks a free key, falls back to another voice model when one is used up

def gemini(model, body, soft=False):
    req = urllib.request.Request(f"{HUB}/v1beta/models/{model}:generateContent",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": (Path.home() / ".gemini_hub_cloud" / "HUB_KEY.txt").read_text().strip()})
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

STYLE = (D / f"{NAME}.style.txt").read_text().strip() if (D / f"{NAME}.style.txt").exists() else os.environ.get("VOICE_STYLE", "")   # optional spoken-tone direction for the model; never printed
if not WAV.exists():
    if CALLERS:                                                   # one request, two speakers: the narrator and the voice on the phone
        runs = []                                                 # consecutive lines of one speaker form one part
        for i, l in enumerate(LINES):
            who = "Caller" if i in CALLERS else "Narrator"
            if runs and runs[-1][0] == who: runs[-1][1].append(l)
            else: runs.append((who, [l]))
        text = [{"text": "\n".join(ls), "speechMetadata": {"speaker": who}} for who, ls in runs]
        if STYLE: text[0]["text"] = STYLE + "\n\n" + text[0]["text"]
        speech = {"multiSpeakerVoiceConfig": {"speakerVoiceConfigs": [
            {"speaker": "Narrator", "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Charon"}}},
            {"speaker": "Caller", "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": os.environ.get("CALL_VOICE", "Algenib")}}}]}}
    else:
        text, speech = (STYLE + "\n\n" if STYLE else "") + "\n".join(LINES), {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Charon"}}}
    parts = gemini(os.environ.get("TTS_MODEL", "gemini-3.8-flash-tts"), {"contents": [{"parts": text if isinstance(text, list) else [{"text": text}]}], "generationConfig": {
        "responseModalities": ["AUDIO"], "speechConfig": speech}})
    audio = base64.b64decode(next(p["inlineData"] for p in parts if "inlineData" in p)["data"])
    if audio[:4] == b"RIFF":
        WAV.write_bytes(audio)
    else:
        with wave.open(str(WAV), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(audio)

def trim_style(wav, first_line):
    """The model reads the tone direction aloud before the narration. Find where the real first line starts (local speech model) and cut everything before it."""
    import re
    from faster_whisper import WhisperModel
    with wave.open(str(wav)) as w:
        sr, ch = w.getframerate(), w.getnchannels(); y = np.frombuffer(w.readframes(w.getnframes()), np.int16)
    z = y.astype(np.float32) / 32768
    if ch == 2: z = z.reshape(-1, 2).mean(1)
    z16 = z[(np.arange(int(len(z) * 16000 / sr)) * sr / 16000).astype(int)]
    segs, _ = WhisperModel("base.en", device="cpu", compute_type="int8").transcribe(z16, language="en", beam_size=1, word_timestamps=True)
    words = [(re.sub(r"[^a-z0-9]", "", w_.word.lower()), w_.start) for sg in segs for w_ in sg.words]
    want = [re.sub(r"[^a-z0-9]", "", t.lower()) for t in first_line.split()][:4]
    for i in range(len(words)):
        hit = sum(1 for k in range(min(4, len(want))) if i + k < len(words) and words[i + k][0] == want[k])
        if hit >= min(3, len(want)) - (1 if len(want) >= 3 else 0) and hit >= 2:
            cut = max(0.0, words[i][1] - 0.25); break
    else: sys.exit("could not find where the narration starts after the tone direction; read the wav before using it")
    print(f"  tone direction removed: first {cut:.1f}s")
    ys = y.reshape(-1, ch)[int(cut * sr):] if ch == 2 else y[int(cut * sr):]
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(ch); w.setsampwidth(2); w.setframerate(sr); w.writeframes(ys.tobytes())
if STYLE and not TIMES.exists(): trim_style(WAV, LINES[0])
with wave.open(str(WAV)) as w:
    sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
print(f"voice: {len(x) / sr:.1f}s")
sys.path.insert(0, str(Path(__file__).resolve().parent))
from align import align
starts, end = align(WAV, LINES)
assert len(starts) == len(LINES) and all(b > a for a, b in zip(starts, starts[1:])), starts
RAW = D / f"{NAME}.raw.wav"
if CALLERS and not RAW.exists():                                 # telephone sound on the caller's lines only: 300-3400 Hz, a little grit, line hiss
    RAW.write_bytes(WAV.read_bytes()); y = x.copy(); bounds = starts + [end]; rng = np.random.default_rng(7)
    for i in sorted(CALLERS):
        a, b = max(0, int((bounds[i] - 0.05) * sr)), min(len(x), int((bounds[i + 1] - 0.02) * sr))
        seg = x[a:b]; f = np.fft.rfftfreq(len(seg), 1 / sr); F = np.fft.rfft(seg)
        F *= 1 / (1 + (300 / np.maximum(f, 1)) ** 4) / (1 + (f / 3400) ** 6); z = np.fft.irfft(F, len(seg))
        z = np.tanh(z / (np.abs(z).max() + 1) * 2.2) * np.abs(seg).max() * 0.9 + rng.standard_normal(len(seg)) * 140
        r = min(len(seg) // 4, int(0.04 * sr)); w = np.ones(len(seg)); w[:r] = np.linspace(0, 1, r); w[len(seg) - r:] = np.linspace(1, 0, r)
        y[a:b] = seg * (1 - w) + z * w
    with wave.open(str(WAV), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.clip(y, -32767, 32767).astype(np.int16).tobytes())
    print("phone sound on lines", sorted(CALLERS))
TIMES.write_text(json.dumps({"starts": starts, "end": end}))
print(starts)
