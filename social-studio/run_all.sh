#!/usr/bin/env bash
# Inverse Group Social Studio — renders -> 8K masters -> social exports -> reels
set -euo pipefail
cd "$(dirname "$0")"

python3 scripts/fetch_renders.py prompts/renders_2026-12-06.json
python3 scripts/enhance_8k.py --input input --output output
[ -f music/inverse_luxe.m4a ] || python3 scripts/make_music.py --seconds 45
python3 scripts/make_reel.py --images output --pattern "*_8K.jpg" \
    --music music/inverse_luxe.m4a --out output/inverse_reel_1080.mp4
python3 scripts/make_reel.py --images output --pattern "*_8K.jpg" \
    --music music/inverse_luxe.m4a --res 2160x3840 --out output/inverse_reel_4k_archive.mp4
echo "Done: see output/"
