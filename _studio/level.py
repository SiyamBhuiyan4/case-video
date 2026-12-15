"""level.py file.wav ... : even out narration loudness. The original is kept as <name>.orig.wav."""
import shutil, sys, wave
from pathlib import Path
import numpy as np
for f in map(Path, sys.argv[1:]):
    orig = f.with_suffix(".orig.wav")
    if not orig.exists(): shutil.copy(f, orig)
    with wave.open(str(orig)) as w:
        sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
    hop = sr // 2
    rms = np.array([np.sqrt((x[i:i + hop] ** 2).mean()) for i in range(0, len(x), hop)])
    voiced = rms > 600
    idx = np.arange(len(rms))
    r = np.interp(idx, idx[voiced], rms[voiced])
    k = np.ones(17) / 17                                   # about 8 seconds, so words keep their own dynamics
    smooth = np.convolve(np.pad(r, 8, mode="edge"), k, "valid")
    gain = np.clip(3500 / smooth, 0.25, 1.6)
    y = x * np.interp(np.arange(len(x)), idx * hop + hop / 2, gain)
    y = np.where(np.abs(y) > 24000, np.sign(y) * (24000 + 8000 * np.tanh((np.abs(y) - 24000) / 8000)), y)
    with wave.open(str(f), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(y.astype(np.int16).tobytes())
    out = np.array([np.sqrt((y[i:i + sr * 10] ** 2).mean()) for i in range(0, len(y), sr * 10)]); out = out[out > 500]
    print(f.parent.parent.parent.name[:3], f.name, "loudness ratio now", round(out.max() / out.min(), 2))
