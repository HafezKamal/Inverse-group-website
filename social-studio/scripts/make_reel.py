#!/usr/bin/env python3
"""
Builds a cinematic vertical Reel / TikTok / Shorts from a folder of stills,
with slow camera moves (each shot moves differently), smooth crossfades,
and a music bed normalised to -14 LUFS / -2 dBTP (two-pass, linear).

  python3 scripts/make_reel.py --images output --pattern "*_8K.jpg" \
      --music music/inverse_luxe.m4a --out output/inverse_reel_1080.mp4

Defaults follow CLAUDE.md section 6.4:
  1080x1920 (the size every platform delivers), 25 fps constant frame rate,
  H.264 High, CRF 17 capped at 20 Mbit/s, BT.709, 2 s keyframe interval,
  AAC 320 kbit/s 48 kHz. Use --res 2160x3840 only for an archive copy.

Why the motion does not jitter or shimmer:
  * each still is rendered at 2x the output size, moved with sub-pixel
    (cubic) interpolation, then downscaled with Lanczos. The old zoompan
    filter snaps the crop window to whole pixels, which steps on fine lines;
  * every move has one speed with a gentle ease in and out;
  * shot length is a whole number of frames, so crossfades land on frames;
  * intermediate clips are lossless, so the image is compressed only once.
"""
import argparse
import json
import re
import subprocess
import tempfile
from pathlib import Path

# (zoom start, zoom end, x start, x end, y start, y end)
# x / y place the window inside the free margin: 0 = left/top edge, 1 = right/bottom edge.
MOVES = [
    (1.00, 1.10, 0.5, 0.5, 0.5, 0.5),   # push in
    (1.10, 1.00, 0.5, 0.5, 0.5, 0.5),   # pull out
    (1.12, 1.12, 0.0, 1.0, 0.5, 0.5),   # pan right
    (1.12, 1.12, 1.0, 0.0, 0.5, 0.5),   # pan left
    (1.12, 1.12, 0.5, 0.5, 1.0, 0.0),   # tilt up
    (1.00, 1.08, 0.3, 0.3, 0.6, 0.6),   # drift in, off-centre
]
TRANSITIONS = ["fade", "smoothleft", "fadeblack", "smoothup", "dissolve", "slideleft"]
COLOUR = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:])
        raise SystemExit(r.returncode)
    return r


def lerp(a, b, e):
    return f"({a}+({b}-{a})*{e})"


def move_filter(move, n, ease):
    """perspective expressions for one move; W/H are the 2x frame, `on` the frame number."""
    z0, z1, x0, x1, y0, y1 = move
    p = f"min(on/{max(n - 1, 1)},1)"
    e = f"((1-{ease})*{p}+{ease}*{p}*{p}*(3-2*{p}))"       # constant speed, soft start and stop
    z, u, v = lerp(z0, z1, e), lerp(x0, x1, e), lerp(y0, y1, e)
    left, top = f"({u}*(W-W/{z}))", f"({v}*(H-H/{z}))"
    right, bottom = f"({left}+W/{z})", f"({top}+H/{z})"
    corners = dict(x0=left, y0=top, x1=right, y1=top, x2=left, y2=bottom, x3=right, y3=bottom)
    return "perspective=" + ":".join(f"{k}='{v}'" for k, v in corners.items()) + \
        ":interpolation=cubic:sense=source:eval=frame"


def loudnorm_json(stderr):
    return json.loads(re.findall(r"\{[^{}]*\}", stderr)[-1])


def master_audio(music, total, td, fade_in=1.0, fade_out=2.5):
    """trim + fades, then two-pass linear loudnorm to -14 LUFS / -2 dBTP at 48 kHz."""
    mix, norm = Path(td) / "mix.wav", Path(td) / "norm.wav"
    run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", music, "-t", f"{total:.3f}",
         "-af", f"afade=t=in:d={fade_in},afade=t=out:st={total - fade_out:.3f}:d={fade_out}",
         "-ar", "48000", "-c:a", "pcm_s24le", str(mix)])
    target = "loudnorm=I=-14:TP=-2:LRA=11"
    m = loudnorm_json(run(["ffmpeg", "-hide_banner", "-i", str(mix), "-af",
                           f"{target}:print_format=json", "-f", "null", "-"]).stderr)
    second = (f"{target}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
              f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:"
              f"offset={m['target_offset']}:linear=true:print_format=json")
    r = loudnorm_json(run(["ffmpeg", "-hide_banner", "-y", "-i", str(mix), "-af", second,
                           "-ar", "48000", "-c:a", "pcm_s24le", str(norm)]).stderr)
    print(f"audio: {m['input_i']} LUFS -> {r['output_i']} LUFS, true peak {r['output_tp']} dBTP "
          f"({r['normalization_type']})")
    return norm


def measure(path):
    """loudness and true peak of the finished file, after AAC encoding."""
    err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-map", "0:a",
               "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)[-1]
    tp = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", err)[-1]
    return i, tp


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--images", default="output")
    p.add_argument("--pattern", default="*_8K.jpg")
    p.add_argument("--music", default="music/inverse_luxe.m4a", help='audio file, or "" for a silent video')
    p.add_argument("--out", default="output/inverse_reel_1080.mp4")
    p.add_argument("--res", default="1080x1920", help="1080x1920 for upload; 2160x3840 for an archive copy")
    p.add_argument("--fps", type=int, default=25, help="25 matches the MAGI-2 clips; never mix rates")
    p.add_argument("--shot", type=float, default=3.2, help="seconds per shot, rounded to whole frames")
    p.add_argument("--xfade", type=float, default=0.6)
    p.add_argument("--ease", type=float, default=0.4, help="0 = linear, 1 = full ease in/out")
    p.add_argument("--crf", type=int, default=17)
    p.add_argument("--maxrate", default=None, help="video bitrate cap; default 20M up to 1080p, 60M above")
    a = p.parse_args()

    W, H = (int(v) for v in a.res.split("x"))
    maxrate = a.maxrate or ("20M" if W * H <= 1080 * 1920 else "60M")
    bufsize = f"{2 * int(maxrate.rstrip('Mm'))}M"
    has_music = bool(a.music) and Path(a.music).is_file()
    if a.music and not has_music:
        raise SystemExit(f"music file not found: {a.music}")
    imgs = sorted(Path(a.images).glob(a.pattern))
    if not imgs:
        raise SystemExit(f"no images match {a.pattern} in {a.images}")
    n = round(a.shot * a.fps)                 # whole frames per shot
    shot = n / a.fps
    fade = round(a.xfade * a.fps) / a.fps     # whole frames per crossfade
    if not 0 < fade < shot:
        raise SystemExit("--xfade must be shorter than --shot")

    with tempfile.TemporaryDirectory() as td:
        clips = []
        for i, img in enumerate(imgs):
            vf = (
                f"scale={2 * W}:{2 * H}:force_original_aspect_ratio=increase:flags=lanczos+accurate_rnd+full_chroma_int,"
                f"crop={2 * W}:{2 * H},format=gbrp,"
                f"loop=loop={n - 1}:size=1:start=0,setpts=N/({a.fps}*TB),"
                f"{move_filter(MOVES[i % len(MOVES)], n, a.ease)},"
                f"scale={W}:{H}:flags=lanczos+accurate_rnd+full_chroma_int:out_color_matrix=bt709:out_range=tv,"
                f"format=yuv420p"
            )
            clip = Path(td) / f"c{i:03d}.mp4"
            print(f"[{i + 1}/{len(imgs)}] {img.name}")
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(img), "-vf", vf, "-r", str(a.fps),
                 "-frames:v", str(n), "-c:v", "libx264", "-qp", "0", "-preset", "veryfast", *COLOUR, str(clip)])
            clips.append(clip)

        # crossfade chain
        inputs, fc, last, offset = [], [], "0:v", 0.0
        for c in clips:
            inputs += ["-i", str(c)]
        for i in range(1, len(clips)):
            offset += shot - fade
            out = f"v{i}"
            t = TRANSITIONS[(i - 1) % len(TRANSITIONS)]
            fc.append(f"[{last}][{i}:v]xfade=transition={t}:duration={fade:.4f}:offset={offset:.4f}[{out}]")
            last = out
        total = shot * len(clips) - fade * (len(clips) - 1)

        cmd = ["ffmpeg", "-y", "-loglevel", "error", *inputs]
        if has_music:
            cmd += ["-i", str(master_audio(a.music, total, td))]
        if fc:
            cmd += ["-filter_complex", ";".join(fc)]
        cmd += ["-map", f"[{last}]" if len(clips) > 1 else "0:v"]
        if has_music:
            cmd += ["-map", f"{len(clips)}:a", "-c:a", "aac", "-b:a", "320k", "-ar", "48000"]
        cmd += ["-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", str(a.crf),
                "-maxrate", maxrate, "-bufsize", bufsize, "-g", str(2 * a.fps), "-keyint_min", str(a.fps),
                "-pix_fmt", "yuv420p", *COLOUR, "-r", str(a.fps), "-fps_mode", "cfr",
                "-movflags", "+faststart", "-t", f"{total:.3f}", a.out]
        run(cmd)
        print(f"wrote {a.out}  ({W}x{H}, {a.fps} fps, {total:.2f}s, {len(clips)} shots, "
              f"CRF {a.crf} capped at {maxrate})")
        if has_music:
            i, tp = measure(a.out)
            print(f"final file: {i} LUFS integrated, true peak {tp} dBTP")


if __name__ == "__main__":
    main()
