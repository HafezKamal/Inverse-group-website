#!/usr/bin/env python3
"""
Beat-cut Reel from image-to-video clips (MAGI-2, 1080x1920, 25 fps).

Hard cuts land on the bar of the music (118 BPM by default); hero shots hold
two bars, the rest one bar. Everything stays at the clips' native 25 fps:
no frame is duplicated or dropped, so camera moves never judder.

  python3 scripts/make_reel_beats.py --manifest prompts/clips_2026-12-06.json \
      --music music/inverse_luxe.m4a --out output/inverse_reel_2026-12-06_25p.mp4

Writes two files that share one video encode:
  <out>                 with the music bed (-14 LUFS, -2 dBTP, two-pass linear)
  <out stem>_nomusic.mp4   for adding a trending sound inside the app

Cut points are rounded to the nearest frame from the start of the reel, not
per shot, so the picture never drifts more than half a frame (20 ms) off the beat.
Clip audio is never used (MAGI-2 can generate sound; the music bed replaces it).
The clips' YUV is not converted, only tagged BT.709, so colours match the previews.
"""
import argparse
import json
import subprocess
import tempfile
import urllib.request
from pathlib import Path

from make_reel import COLOUR, master_audio, measure, run


def probe(path):
    out = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets",
               "-show_entries", "stream=width,height,r_frame_rate,nb_read_packets", "-of", "json", path]).stdout
    s = json.loads(out)["streams"][0]
    num, den = (int(v) for v in s["r_frame_rate"].split("/"))
    return s["width"], s["height"], num / den, int(s["nb_read_packets"])


def fetch(urls, folder):
    folder.mkdir(parents=True, exist_ok=True)
    paths = {}
    for cid, url in urls.items():
        dst = folder / f"{cid}.mp4"
        if not dst.is_file() or dst.stat().st_size == 0:
            print(f"download {cid}")
            req = urllib.request.Request(url, headers={"User-Agent": "inverse-social-studio"})
            with urllib.request.urlopen(req, timeout=120) as r, open(dst, "wb") as f:
                f.write(r.read())
        paths[cid] = dst
    return paths


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--manifest", default="prompts/clips_2026-12-06.json")
    p.add_argument("--clips", default=None, help="folder with <id>.mp4; default input/clips_<date>/")
    p.add_argument("--music", default="music/inverse_luxe.m4a", help='audio file, or "" for no music version only')
    p.add_argument("--out", default=None, help="default output/inverse_reel_<date>_25p.mp4")
    p.add_argument("--fps", type=int, default=25, help="must equal the clips' frame rate")
    p.add_argument("--bpm", type=float, default=None, help="default: manifest reel.bpm, else 118")
    p.add_argument("--hero", default=None, help="ids that hold two bars, e.g. 01,04,08; default: manifest")
    p.add_argument("--trim-in", type=float, default=0.0, help="seconds skipped at the start of every clip")
    p.add_argument("--crf", type=int, default=17)
    a = p.parse_args()

    m = json.load(open(a.manifest))
    date = m.get("date", "reel")
    reel = m.get("reel", {})
    bpm = a.bpm or reel.get("bpm", 118)
    hero = set(a.hero.split(",") if a.hero else reel.get("hero_shots", []))
    bar = 4 * 60 / bpm
    urls = m["clips"].get("urls", {})
    ids = sorted(m["clips"]["ids"])
    folder = Path(a.clips) if a.clips else Path("input") / f"clips_{date}"
    paths = fetch(urls, folder) if urls else {}
    for cid in ids:
        paths.setdefault(cid, folder / f"{cid}.mp4")
        if not paths[cid].is_file():
            raise SystemExit(f"missing clip {cid}: {paths[cid]} (no url in the manifest)")
    out = Path(a.out or f"output/inverse_reel_{date}_25p.mp4")
    out.parent.mkdir(parents=True, exist_ok=True)
    silent = out.with_name(out.stem + "_nomusic.mp4")

    # cut points on the bar, rounded once from the start of the reel
    bars, edges = 0, [0]
    for cid in ids:
        bars += 2 if cid in hero else 1
        edges.append(round(bars * bar * a.fps))
    skip = round(a.trim_in * a.fps)
    inputs, fc = [], []
    for k, cid in enumerate(ids):
        w, h, fps, frames = probe(str(paths[cid]))
        need = edges[k + 1] - edges[k]
        if abs(fps - a.fps) > 0.01:
            raise SystemExit(f"clip {cid} is {fps:g} fps; the reel is {a.fps} fps. Never mix rates: "
                             f"re-render the clip or pass --fps {fps:g} for all clips")
        if skip + need > frames:
            raise SystemExit(f"clip {cid} has {frames} frames; needs {skip + need}")
        if (w, h) != (1080, 1920):
            print(f"note: clip {cid} is {w}x{h}; it will be scaled to 1080x1920")
        inputs += ["-i", str(paths[cid])]
        fit = "" if (w, h) == (1080, 1920) else "scale=1080:1920:flags=lanczos,"
        fc.append(f"[{k}:v]trim=start_frame={skip}:end_frame={skip + need},setpts=PTS-STARTPTS,{fit}"
                  f"setsar=1[s{k}]")
        print(f"{cid}: {need} frames ({need / a.fps:.3f} s){'  hero' if cid in hero else ''}")
    fc.append("".join(f"[s{k}]" for k in range(len(ids))) +
              f"concat=n={len(ids)}:v=1:a=0,"
              f"setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv[v]")
    total = edges[-1] / a.fps

    run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(fc), "-map", "[v]",
         "-an", "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", str(a.crf),
         "-maxrate", "20M", "-bufsize", "40M", "-g", str(2 * a.fps), "-keyint_min", str(a.fps),
         "-pix_fmt", "yuv420p", *COLOUR, "-r", str(a.fps), "-fps_mode", "cfr",
         "-movflags", "+faststart", str(silent)])
    print(f"wrote {silent}  (1080x1920, {a.fps} fps, {edges[-1]} frames = {total:.3f} s, {bars} bars @ {bpm:g} BPM)")

    if a.music:
        if not Path(a.music).is_file():
            raise SystemExit(f"music file not found: {a.music}")
        with tempfile.TemporaryDirectory() as td:
            norm = master_audio(a.music, total, td, fade_in=0.05, fade_out=2.0)
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent), "-i", str(norm),
                 "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-ar", "48000",
                 "-movflags", "+faststart", "-shortest", str(out)])
        i, tp = measure(str(out))
        print(f"wrote {out}  (final file: {i} LUFS integrated, true peak {tp} dBTP)")


if __name__ == "__main__":
    main()
