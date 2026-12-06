#!/usr/bin/env python3
"""
Ask Claude to write NEW shot prompts for the library — every one a different
camera angle / light / space from what is already in prompts/shots.json.

  pip install anthropic
  ant auth login          # or: export ANTHROPIC_API_KEY=...
  python3 scripts/claude_prompt_generator.py --count 12
  python3 scripts/claude_prompt_generator.py --count 6 --categories "Swimming Pool,Landscape" \
      --brief "Emirates Hills villa, Mediterranean-modern, olive and travertine palette"
  python3 scripts/claude_prompt_generator.py --dry-run   # show the request, call nothing

New shots are appended to prompts/shots.json (ids are numbered on), ready to
paste into Rerender / ChatGPT / Midjourney or to send to Higgsfield.
"""
import argparse
import json
import sys
from pathlib import Path
from typing import List, Literal

from pydantic import BaseModel

LIB = Path(__file__).resolve().parent.parent / "prompts" / "shots.json"
MODEL = "claude-opus-5-5"

Category = Literal["Architecture", "Interior", "Landscape", "Swimming Pool",
                   "Construction", "Commercial", "Detail"]
Aspect = Literal["4:5", "9:16", "1:1", "16:9"]


class Shot(BaseModel):
    slug: str              # short kebab-case name, e.g. "pool-cabana-dawn"
    category: Category
    aspect: Aspect
    camera: str            # shot type + lens, e.g. "worm's-eye, 14mm"
    light: str             # time of day / light quality
    prompt: str            # the full image prompt (subject, materials, light, composition)
    move: str              # camera move for the video version, e.g. "Crane up"
    motion: str            # image-to-video prompt: that move plus the natural micro-motion in the scene


class ShotList(BaseModel):
    shots: List[Shot]


SYSTEM = """You are the creative director and architectural photographer for a \
Dubai design & build company (villas, interiors, landscape and pools). You write \
image-generation prompts that read like a real photographer's shot brief, so the \
result looks like a photograph, not a CGI render.

Every prompt you write:
- names one real-world space or detail and the precise materials in it (stone, timber, \
metal, fabric, planting), with natural imperfections where they would really be;
- names the camera position and lens and a single, specific light condition;
- is set in the UAE / Gulf context when a location shows;
- contains no people's faces, no text, no logos.

Across the set, no two shots share the same camera position + light pairing, and no \
shot repeats one already in the library you are given. Vary scale too: wide establishing \
shots, mid shots, and close material details.

Each shot also gets a motion prompt for turning the finished still into a 5-second \
video: one camera move a real operator could do (name it in `move`), plus the small \
natural motion that would really be there (water, leaves, fabric, flame, light). The \
building and furniture never change shape. Vary the moves across the set as well."""


def build_request(existing: list, count: int, categories: list, brief: str) -> str:
    seen = "\n".join(f"- {s['id']} ({s['category']}): {s['prompt'][:160]}" for s in existing)
    cats = ", ".join(categories)
    return (
        f"Write {count} new shots for the library, spread across: {cats}.\n"
        f"Project brief: {brief or 'Inverse Group portfolio, contemporary luxury, warm neutral palette.'}\n\n"
        "Already in the library (do not repeat these angles or ideas):\n"
        f"{seen}\n\n"
        "Use 9:16 for shots meant to open a Reel, 4:5 for feed posts. Keep each prompt "
        "between 60 and 120 words and leave camera-body and grain wording out of it: the "
        "library adds its own realism suffix. Keep each motion prompt to 25-45 words."
    )


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--count", type=int, default=12)
    p.add_argument("--categories", default="Architecture,Interior,Landscape,Swimming Pool,Construction,Detail")
    p.add_argument("--brief", default="")
    p.add_argument("--effort", default="high", choices=["low", "medium", "high", "xhigh", "max"])
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()

    lib = json.loads(LIB.read_text(encoding="utf-8"))
    user = build_request(lib["shots"], a.count, [c.strip() for c in a.categories.split(",")], a.brief)
    if a.dry_run:
        print(f"model: {MODEL}  effort: {a.effort}\n\nSYSTEM:\n{SYSTEM}\n\nUSER:\n{user}")
        return

    import anthropic

    client = anthropic.Anthropic()  # ANTHROPIC_API_KEY, or an `ant auth login` profile
    try:
        response = client.beta.messages.parse(
            model=MODEL,
            max_tokens=16000,
            system=SYSTEM,
            messages=[{"role": "user", "content": user}],
            output_config={"effort": a.effort},
            output_format=ShotList,
            # If the model declines for a policy reason, the API retries on its default fallback.
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
        )
    except anthropic.AuthenticationError:
        sys.exit("No valid credentials: run `ant auth login` or set ANTHROPIC_API_KEY.")
    except anthropic.RateLimitError:
        sys.exit("Rate limited even after retries; try again in a minute.")
    except anthropic.APIStatusError as e:
        sys.exit(f"API error {e.status_code}: {e.message}")
    except anthropic.APIConnectionError:
        sys.exit("Could not reach the Claude API; check the network.")

    if response.stop_reason == "refusal":
        sys.exit(f"Claude declined: {response.stop_details.explanation if response.stop_details else ''}")
    if response.stop_reason == "max_tokens" or response.parsed_output is None:
        sys.exit("The answer was cut off; run again with a smaller --count.")

    start = len(lib["shots"]) + 1
    added = []
    for i, s in enumerate(response.parsed_output.shots):
        shot = {
            "id": f"{start + i:02d}-{s.slug}",
            "category": s.category,
            "aspect": s.aspect,
            "camera": s.camera,
            "light": s.light,
            "prompt": s.prompt,
            "move": s.move,
            "motion": s.motion,
            "source": "claude",
        }
        lib["shots"].append(shot)
        added.append(shot)

    LIB.write_text(json.dumps(lib, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for s in added:
        print(f"+ {s['id']:<36} {s['category']:<14} {s['aspect']:<5} {s['camera']} / {s['light']}")
    print(f"\n{len(added)} shots added to {LIB}  (served by {response.model})")


if __name__ == "__main__":
    main()
