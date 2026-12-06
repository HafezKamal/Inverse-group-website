#!/usr/bin/env python3
"""Download the Higgsfield renders listed in a manifest into input/.

  python3 scripts/fetch_renders.py prompts/renders_2026-12-06.json
"""
import json
import sys
import urllib.request
from pathlib import Path

manifest = Path(sys.argv[1] if len(sys.argv) > 1 else "prompts/renders_2026-12-06.json")
out = Path("input")
out.mkdir(exist_ok=True)
for r in json.loads(manifest.read_text())["renders"]:
    dest = out / f"{r['id']}.png"
    if dest.exists():
        print("skip", dest.name)
        continue
    print("get ", dest.name)
    urllib.request.urlretrieve(r["url"], dest)
print("done ->", out.resolve())
