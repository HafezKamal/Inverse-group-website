#!/usr/bin/env python3
"""
Turns prompts/shots.json into ready-to-paste prompts for each tool:

  prompts/PROMPTS_chatgpt.md      ChatGPT / GPT Image (and Higgsfield GPT Image 2.6)
  prompts/PROMPTS_midjourney.md   Midjourney (with --ar / --style raw / --stylize)
  prompts/PROMPTS_rerender.md     Rerender AI (render on top of YOUR 3D model screenshot)
  prompts/PROMPTS_video.md        image-to-video: one camera-move prompt per finished image

  python3 scripts/export_prompts.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "prompts"
lib = json.loads((ROOT / "shots.json").read_text(encoding="utf-8"))
suffix = lib["realism_suffix"]
shots = lib["shots"]

# Short realism wording for tools that work better with fewer words.
SHORT = ("editorial architectural photograph, true-to-life materials with natural imperfections, "
         "accurate colour, soft contact shadows, subtle film grain, no CGI look, no text")


def chatgpt():
    out = ["# ChatGPT / GPT Image prompts\n",
           "Paste one block per message. Ask for the aspect ratio in words; ask for edits in the same chat "
           "(\"warmer light\", \"lower camera\") instead of starting over.\n"]
    for s in shots:
        out.append(f"## {s['id']} — {s['category']} ({s['aspect']})\n\n```text\n"
                   f"Create a photorealistic {s['aspect']} image. {s['prompt']} {suffix}\n```\n")
    return "\n".join(out)


def midjourney():
    out = ["# Midjourney prompts\n",
           "`--style raw` removes Midjourney's own beautifying (the main source of the \"AI look\"); "
           "keep `--stylize` low. Upscale the chosen image with the Upscale (Subtle) button.\n"]
    for s in shots:
        out.append(f"## {s['id']} — {s['category']}\n\n```text\n"
                   f"{s['prompt']} {SHORT} --ar {s['aspect']} --style raw --stylize 50\n```\n")
    return "\n".join(out)


def rerender():
    out = ["# Rerender AI prompts\n",
           "Rerender turns a screenshot of YOUR model (SketchUp, Revit, Rhino, Archicad, a sketch or a site "
           "photo) into a render, so the building stays yours. Steps:\n",
           "1. Export the view from your model at the angle named in the shot (camera matters more than the prompt).",
           "2. Upload it, pick Exterior / Interior / Landscape to match the category.",
           "3. Paste the prompt below. Keep the setting that controls how freely it changes the image low, "
           "so the geometry is kept; raise it only for early concept views.",
           "4. Upscale inside Rerender, then run `scripts/enhance_8k.py` on the result.\n"]
    for s in shots:
        out.append(f"## {s['id']} — {s['category']}\n\n```text\n{s['prompt']} {SHORT}\n```\n")
    return "\n".join(out)


def video():
    """Image-to-video: one motion prompt per finished image, each a different camera move."""
    vsuffix = lib.get("video_suffix", "")
    urls = {}
    for manifest in sorted(ROOT.glob("renders_*.json")):
        for r in json.loads(manifest.read_text(encoding="utf-8"))["renders"]:
            urls[r["id"]] = r["url"]
    out = ["# برومبتات الفيديو (Image-to-Video)\n",
           "كل صورة ليها حركة كاميرا مختلفة. الملف ده بيشتغل على أي أداة بتحوّل صورة لفيديو "
           "(Higgsfield، Veo، Kling، Runway، وغيرهم).\n",
           "**الخطوات لكل لقطة:**\n",
           "1. افتح لينك الصورة ونزّلها (أو خدها من مكتبة Higgsfield بتاعتك).",
           "2. في أداة الفيديو اختار **Image to Video** وارفع الصورة كـ **first frame / start image**.",
           "3. الصق البرومبت اللي تحت الصورة زي ما هو.",
           "4. الإعدادات: المدة **5 ثواني**، الجودة **1080p**، والصوت **مقفول** (الموسيقى بتتحط في المونتاج).",
           "5. المقاس: الصور 9:16 اختار لها **9:16**. الصور 4:5 اختار لها **3:4** عشان التكوين يفضل زي ما هو "
           "(لو اخترت 9:16 الأداة هتقص من الجناب).",
           "6. نزّل الكليبات ورتّبها في CapCut أو Edits وحط الموسيقى.\n"]
    for s in shots:
        motion = s.get("motion", "Slow, smooth cinematic push-in. Only subtle natural motion.")
        move = s.get("move", "Push-in")
        out.append(f"## {s['id']} — {s['category']} — {move} (الصورة {s['aspect']})\n")
        if s["id"] in urls:
            out.append(f"[الصورة]({urls[s['id']]})\n")
        out.append(f"```text\n{motion} {vsuffix}\n```\n")
    return "\n".join(out)


for name, fn in [("chatgpt", chatgpt), ("midjourney", midjourney), ("rerender", rerender), ("video", video)]:
    path = ROOT / f"PROMPTS_{name}.md"
    path.write_text(fn(), encoding="utf-8")
    print("wrote", path.relative_to(ROOT.parent))
