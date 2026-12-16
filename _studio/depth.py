#!/usr/bin/env python3
"""depth.py <case numbers...>   Makes a depth map for every photo a case uses: <case>/video/depth/<key>.png (white = near, black = far).
engine6.js uses these for the 2.5D camera (the photo is cut into depth layers that move at different speeds).
Model: Depth Anything V2 small (ONNX, downloaded once from Hugging Face into _studio/models/).
Setup:  pip install onnxruntime pillow numpy huggingface_hub   (on an Intel Mac use Python 3.11 and "onnxruntime<1.20")
A map that already exists is kept, so running it again only does new photos."""
import importlib, sys
from pathlib import Path
import numpy as np
from PIL import Image

STUDIO = Path(__file__).resolve().parent; ROOT = STUDIO.parent
MODEL = STUDIO / "models" / "depth_anything_v2_small.onnx"

def model():
    if not MODEL.exists():
        from huggingface_hub import hf_hub_download
        MODEL.parent.mkdir(exist_ok=True)
        Path(hf_hub_download("onnx-community/depth-anything-v2-small", "onnx/model.onnx", local_dir=str(STUDIO / "models" / "dl"))).replace(MODEL)
    import onnxruntime as ort
    prov = [p for p in ("CUDAExecutionProvider", "CoreMLExecutionProvider", "CPUExecutionProvider") if p in ort.get_available_providers()]
    return ort.InferenceSession(str(MODEL), providers=prov)

def depth(sess, path):
    im = Image.open(path).convert("RGB"); w, h = im.size
    s = 518 / min(w, h); W, H = max(14, round(w * s / 14) * 14), max(14, round(h * s / 14) * 14)
    if max(W, H) > 1036: k = 1036 / max(W, H); W, H = round(W * k / 14) * 14, round(H * k / 14) * 14
    x = (np.asarray(im.resize((W, H), Image.BICUBIC), np.float32) / 255 - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
    d = sess.run(None, {sess.get_inputs()[0].name: x.transpose(2, 0, 1)[None].astype(np.float32)})[0][0]
    lo, hi = np.percentile(d, 2), np.percentile(d, 98); d = np.clip((d - lo) / max(1e-6, hi - lo), 0, 1)
    out = Image.fromarray((d * 255).astype(np.uint8)).resize((min(960, w), round(min(960, w) * h / w)), Image.BILINEAR)
    return out

def main(nums):
    sys.path.insert(0, str(STUDIO)); sess = None
    for num in nums:
        story = importlib.import_module(f"story_{num}")
        case = next(p for p in ROOT.glob(f"{num}_*") if p.is_dir()); v = case / "video"; out = v / "depth"; out.mkdir(exist_ok=True)
        imgs = dict(story.IMAGES)
        if num == "001":
            from story_001_extra import EXTRA  # noqa: F401  (same images)
        done = 0
        for key, rel in imgs.items():
            src = (v / rel).resolve(); dst = out / f"{key}.png"
            if not src.exists() or dst.exists(): continue
            sess = sess or model(); depth(sess, src).save(dst); done += 1
        print(f"{num}: {done} new depth maps, {len(list(out.glob('*.png')))} in {out.relative_to(ROOT)}", flush=True)

if __name__ == "__main__":
    main(sys.argv[1:] or ["001", "002", "003", "004", "005"])
