#!/usr/bin/env python3
"""
Builds a cinematic vertical Reel / TikTok / Shorts from a folder of images,
with slow camera moves (each shot moves differently), smooth crossfades,
and a music bed normalised to -14 LUFS (the platforms' loudness target).

  python3 scripts/make_reel.py --images output --pattern "*_8K.jpg" \
      --music music/inverse_luxe.m4a --out output/inverse_reel_4k.mp4

Defaults: 2160x3840 (4K vertical), 30 fps, 3.2 s per shot, 0.6 s xfade,
H.264 High, CRF 14 (visually lossless). Use --res 1080x1920 for a light file.
Images are rendered at 2x the output size before moving, so motion stays
razor-sharp with no shimmer.
"""
import argparse
import subprocess
import tempfile
from pathlib import Path

MOVES = [
    # (zoom expression, x expression, y expression)   — iw/ih are of the 2x source
    ("1+0.10*on/{n}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),                 # push in
    ("1.10-0.10*on/{n}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),              # pull out
    ("1.12", "(iw-iw/zoom)*on/{n}", "ih/2-(ih/zoom/2)"),                       # pan right
    ("1.12", "(iw-iw/zoom)*(1-on/{n})", "ih/2-(ih/zoom/2)"),                   # pan left
    ("1.12", "iw/2-(iw/zoom/2)", "(ih-ih/zoom)*(1-on/{n})"),                   # tilt up
    ("1+0.08*on/{n}", "(iw-iw/zoom)*0.3", "(ih-ih/zoom)*0.6"),                 # drift-in off-centre
]
TRANSITIONS = ["fade", "smoothleft", "fadeblack", "smoothup", "dissolve", "slideleft"]


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:])
        raise SystemExit(r.returncode)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--images", default="output")
    p.add_argument("--pattern", default="*_8K.jpg")
    p.add_argument("--music", default="music/inverse_luxe.m4a", help='audio file, or "" for a silent video')
    p.add_argument("--out", default="output/inverse_reel_4k.mp4")
    p.add_argument("--res", default="2160x3840")
    p.add_argument("--fps", type=int, default=30)
    p.add_argument("--shot", type=float, default=3.2)
    p.add_argument("--xfade", type=float, default=0.6)
    p.add_argument("--crf", type=int, default=14)
    a = p.parse_args()

    W, H = (int(v) for v in a.res.split("x"))
    has_music = bool(a.music) and Path(a.music).is_file()
    if a.music and not has_music:
        raise SystemExit(f"music file not found: {a.music}")
    imgs = sorted(Path(a.images).glob(a.pattern))
    if not imgs:
        raise SystemExit(f"no images match {a.pattern} in {a.images}")
    n = int(a.shot * a.fps)

    with tempfile.TemporaryDirectory() as td:
        clips = []
        for i, img in enumerate(imgs):
            z, x, y = (e.format(n=n) for e in MOVES[i % len(MOVES)])
            vf = (
                f"scale={2*W}:{2*H}:force_original_aspect_ratio=increase:flags=lanczos,"
                f"crop={2*W}:{2*H},"
                f"zoompan=z='{z}':x='{x}':y='{y}':d={n}:s={W}x{H}:fps={a.fps},"
                f"format=yuv420p"
            )
            clip = Path(td) / f"c{i:03d}.mp4"
            print(f"[{i + 1}/{len(imgs)}] {img.name}")
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(img), "-vf", vf,
                 "-frames:v", str(n), "-c:v", "libx264", "-crf", "10", "-preset", "medium", str(clip)])
            clips.append(clip)

        # crossfade chain
        inputs, fc, last, offset = [], [], "0:v", 0.0
        for c in clips:
            inputs += ["-i", str(c)]
        for i in range(1, len(clips)):
            offset += a.shot - a.xfade
            out = f"v{i}"
            t = TRANSITIONS[(i - 1) % len(TRANSITIONS)]
            fc.append(f"[{last}][{i}:v]xfade=transition={t}:duration={a.xfade}:offset={offset:.3f}[{out}]")
            last = out
        total = a.shot * len(clips) - a.xfade * (len(clips) - 1)

        audio_idx = len(clips)
        cmd = ["ffmpeg", "-y", "-loglevel", "error", *inputs]
        if has_music:
            cmd += ["-stream_loop", "-1", "-i", a.music]
            fc.append(
                f"[{audio_idx}:a]atrim=0:{total:.3f},afade=t=in:d=1,"
                f"afade=t=out:st={total-2.5:.3f}:d=2.5,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
            )
        filt = ";".join(fc) if fc else None
        if filt:
            cmd += ["-filter_complex", filt]
        cmd += ["-map", f"[{last}]" if len(clips) > 1 else "0:v"]
        if has_music:
            cmd += ["-map", "[a]", "-c:a", "aac", "-b:a", "320k", "-ar", "48000"]
        cmd += ["-c:v", "libx264", "-profile:v", "high", "-crf", str(a.crf), "-preset", "slow",
                "-pix_fmt", "yuv420p", "-r", str(a.fps), "-movflags", "+faststart",
                "-t", f"{total:.3f}", a.out]
        run(cmd)
        print(f"wrote {a.out}  ({W}x{H}, {total:.1f}s, {len(clips)} shots)")


if __name__ == "__main__":
    main()
