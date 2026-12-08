#!/usr/bin/env python3
"""
Inverse Group — 8K master + social-media export pipeline.

For every image in --input it:
  1. Upscales to an 8K master (long side 7680 px) in small Lanczos steps,
     with a light unsharp mask after each step (less ringing / pixelation
     than one big jump). If `realesrgan-ncnn-vulkan` is on PATH it is used
     first for a real AI 4x upscale, then Lanczos finishes to exactly 8K.
  2. "De-AI" finishing: gentle S-curve, slight highlight roll-off,
     optional chromatic warmth (off by default: no yellow cast), and fine luminance film grain so surfaces
     don't look plastic. Every amount is a CLI flag; set to 0 to disable.
  3. Exports:
       <name>_8K_master.tif      16-bit TIFF, lossless (for print / archive)
       <name>_8K.jpg             quality 100, 4:4:4 chroma
       <name>_IG_feed_4x5.jpg    1440x1800  (Instagram feed, max quality)
       <name>_IG_square.jpg      1440x1440
       <name>_story_9x16.jpg     2160x3840  (Stories / Reels / TikTok cover)
       <name>_linkedin_16x9.jpg  3840x2160
     Crops are center-weighted; use --focus x,y (0-1) to move the crop.

Usage:
  python3 scripts/enhance_8k.py --input input --output output
  python3 scripts/enhance_8k.py --input input --output output --grain 0 --no-tiff
"""
import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

EXTS = {".png", ".jpg", ".jpeg", ".webp", ".tif", ".tiff"}
LONG_8K = 7680

SOCIAL = {
    "IG_feed_4x5": (1440, 1800),
    "IG_square": (1440, 1440),
    "story_9x16": (2160, 3840),
    "linkedin_16x9": (3840, 2160),
}


def ai_upscale(path: Path) -> Image.Image | None:
    """Real-ESRGAN 4x if installed (https://github.com/xinntao/Real-ESRGAN)."""
    exe = shutil.which("realesrgan-ncnn-vulkan")
    if not exe:
        return None
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "up.png"
        r = subprocess.run([exe, "-i", str(path), "-o", str(out), "-n", "realesrgan-x4plus"],
                           capture_output=True)
        if r.returncode == 0 and out.exists():
            return Image.open(out).convert("RGB")
    return None


def stepped_lanczos(img: Image.Image, target: tuple[int, int], sharpen: float) -> Image.Image:
    w, h = img.size
    tw, th = target
    while w * 1.5 < tw:
        w, h = int(w * 1.5), int(h * 1.5)
        img = img.resize((w, h), Image.LANCZOS)
        if sharpen > 0:
            img = img.filter(ImageFilter.UnsharpMask(radius=1.2, percent=int(40 * sharpen), threshold=2))
    img = img.resize((tw, th), Image.LANCZOS)
    if sharpen > 0:
        img = img.filter(ImageFilter.UnsharpMask(radius=0.8, percent=int(60 * sharpen), threshold=1))
    return img


def finish(img: Image.Image, contrast: float, warmth: float, grain: float, seed: int) -> np.ndarray:
    """Returns float32 RGB array in 0..1."""
    a = np.asarray(img, dtype=np.float32) / 255.0
    if contrast:
        # soft S-curve around mid-grey
        a = a + contrast * (a - 0.5) * (1 - np.abs(2 * a - 1))
    # highlight roll-off (kills the clipped "render" whites)
    a = np.where(a > 0.92, 0.92 + (a - 0.92) * 0.6, a)
    if warmth:
        a[..., 0] *= 1 + warmth
        a[..., 2] *= 1 - warmth
    if grain:
        rng = np.random.default_rng(seed)
        h, w = a.shape[:2]
        # grain at half res then upscaled -> organic clumps, not digital noise
        g = rng.normal(0, 1, (h // 2 + 1, w // 2 + 1)).astype(np.float32)
        g = np.asarray(Image.fromarray(g).resize((w, h), Image.BILINEAR))
        lum = a.mean(axis=2, keepdims=True)
        mask = 4 * lum * (1 - lum)  # strongest in mid-tones, like real film
        a = a + grain * 0.02 * g[..., None] * mask
    return np.clip(a, 0, 1)


def to8(a: np.ndarray) -> Image.Image:
    return Image.fromarray((a * 255 + 0.5).astype(np.uint8))


def save_tiff16(a: np.ndarray, path: Path) -> None:
    try:
        import tifffile
        tifffile.imwrite(path, (a * 65535 + 0.5).astype(np.uint16), compression="zlib")
    except ImportError:
        to8(a).save(path.with_suffix(".png"), optimize=True)


def crop_to(img: Image.Image, size: tuple[int, int], focus: tuple[float, float]) -> Image.Image:
    tw, th = size
    w, h = img.size
    scale = max(tw / w, th / h)
    nw, nh = int(round(w * scale)), int(round(h * scale))
    r = img.resize((nw, nh), Image.LANCZOS)
    left = int((nw - tw) * focus[0])
    top = int((nh - th) * focus[1])
    return r.crop((left, top, left + tw, top + th))


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--input", default="input")
    p.add_argument("--output", default="output")
    p.add_argument("--sharpen", type=float, default=1.0)
    p.add_argument("--contrast", type=float, default=0.06)
    p.add_argument("--warmth", type=float, default=0.0,
                   help="red/blue balance shift; keep 0 (brand rule: no yellow cast)")
    p.add_argument("--grain", type=float, default=0.6)
    p.add_argument("--focus", default="0.5,0.5")
    p.add_argument("--no-tiff", action="store_true")
    args = p.parse_args()

    focus = tuple(float(v) for v in args.focus.split(","))
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    files = sorted(f for f in Path(args.input).iterdir() if f.suffix.lower() in EXTS)
    if not files:
        print("No images found in", args.input)
        return

    for i, f in enumerate(files):
        print(f"[{i + 1}/{len(files)}] {f.name}")
        src = Image.open(f).convert("RGB")
        base = ai_upscale(f) or src
        w, h = base.size
        s = LONG_8K / max(w, h)
        target = (int(round(w * s)), int(round(h * s)))
        master = stepped_lanczos(base, target, args.sharpen) if s > 1 else base.resize(target, Image.LANCZOS)
        a = finish(master, args.contrast, args.warmth, args.grain, seed=i)

        stem = f.stem
        if not args.no_tiff:
            save_tiff16(a, out / f"{stem}_8K_master.tif")
        m8 = to8(a)
        m8.save(out / f"{stem}_8K.jpg", quality=100, subsampling=0)
        for name, size in SOCIAL.items():
            crop_to(m8, size, focus).save(out / f"{stem}_{name}.jpg", quality=97, subsampling=0)
        print(f"    8K master {target[0]}x{target[1]} + {len(SOCIAL)} social exports")


if __name__ == "__main__":
    main()
