# CLAUDE.md: Inverse Group Social Studio

Design-system and Figma rules for this repository. Read this before generating images, video,
captions or Figma frames for Inverse Group (Dubai design & build).

Facts about platforms, Figma limits and AI-labelling rules were checked on **7 Dec 2026**; the
sources are in the research report delivered with this file ("مواصفات المنصات وفيجما ووسم الذكاء
الاصطناعي"). Re-check anything marked *(changes often)* before relying on it after early 2027.

## ملخص سريع (لحافظ)

- الريبو ده **مفيهوش كود واجهة**: هو أدوات Python للصور والفيديو. الألوان والخطوط ومكوّنات الموقع في الـ **Design System على Claude** (السطر اللي بعده)، وكروت البوردات والسوشيال في **Figma**، والملف ده بيربط الكل.
- **الـ Design System** (الألوان فاتح وغامق، الخطوط، المسافات، 12 مكوّن بمعاينات عربي وإنجليزي، اللوجو والخامات والأيقونات) على Claude: https://claude.ai/artifact/2w1xZquAMqmaHGhVjy9yAq . اقرأ الـ README بتاعه قبل أي تصميم.
- **ألوان البراند** (من الموقع، اعتمدها حافظ 8 ديسمبر 2026): خلفية عاجي `#F5F1EA`، نص `#24211E`، نص ثانوي `#5D5952`، ترافرتين `#E7DDCC`، وبرونز `#9C7A4D` للخطوط الرفيعة بس. **الخطوط**: Cairo وTajawal للعربي في كل حاجة، وPlus Jakarta Sans للعناوين وInter للنصوص الإنجليزي في الشغل الجديد.
- **ممنوع** الأصفر والدهبي اللي شكله AI في الإضاءة والخامات: الإضاءة النهارية محايدة (5500K). **اللوجو الرسمي الدهبي على أسود** بيتحط زي ما هو من الملف الأصلي، والـ AI ممنوع يرسمه.
- **من 2 ديسمبر 2026** إنستجرام وفيسبوك بيلزموا بزرار "AI info" على **الصور** الواقعية المعمولة بالـ AI كمان، مش الفيديو بس. كلمة *Concept* على الصورة متكفيش لوحدها.
- **فيجما على خطة Starter**: حد الـ MCP خلص النهارده (20 طلب في الشهر). أي شغل فيجما كبير محتاج خطة Professional بـ Full seat.
- **بلاش Burj Khalifa ودبي مول** في صور إعلانية من غير إذن مكتوب من إعمار، حتى لو الصورة متولدة بالـ AI.
- **الفيديو**: كل مصدر بالفريم ريت بتاعه (كليبات MAGI-2 ‏25fps، أفلام V01–V05 ‏24fps)، وممنوع نخلط 24 و25 في مونتاج واحد. الصوت −14 LUFS بمرورين.
- **الموقع نهاري بس** (مفيش ليل ولا LED)؛ الليل والـ blue hour للسوشيال بس. تفاصيل الموقع وقرارات 8 ديسمبر في قسم 13.

---

## 0. What this repo is

| Item | Value |
|---|---|
| Repo | `HafezKamal/Inverse-group-website` (despite the name, it holds no website code yet) |
| Working branch | `claude/social-media-design-8k-qr159l` (also the default branch) |
| Contents | `social-studio/`: a Python pipeline that turns AI renders into 8K masters, platform exports and Reels, plus a prompt library |
| UI code | None. No React/Vue, no CSS, no bundler, no Storybook |
| Design system source of truth | Brand tokens: the website's `style.css` palette and type (decided 8 Dec 2026, section 1). Figma (two files, section 8) holds the board and social components; the Claude Design System (next row) holds every token and the website components in one place |
| Design System (Claude) | https://claude.ai/artifact/2w1xZquAMqmaHGhVjy9yAq (private to Hafez until he shares it). Light and dark colour tokens, 22 type styles (English, Arabic, boards), spacing, radius, shadows, 12 components with live English/Arabic previews, the official logos, finish swatches, icons and sample renders. Built 8 Dec 2026 from the v5 `style.css` / `script.js` and the decisions in 13.3. Read its `README.md` before designing; when a rule here changes, update it there too |
| Brand | Inverse Group, Dubai Design & Build. Website `www.inversegroup.ae` |

All visuals produced here are **AI concept visuals, not photographs of built projects**
(section 10).

**Guiding principle: native in, capped out.** Keep the source's native resolution and frame rate
(MAGI-2 = 1080p, 25 fps; the V01–V05 films = 3840 × 2160, 24 fps), export to the tightest platform cap (Instagram stores 1080 px; Meta's
API caps at 1440 px stills / 1920 px video / 25 Mbps; LinkedIn 5 MB per image; Figma 4096 px),
and keep 4K/8K for archive, print and the website only.

---

## 1. Design tokens

### 1.1 Brand colour tokens (decided 8 Dec 2026)

The brand palette is the website's `style.css` palette (full light and dark sets in 13.2). The
Figma review file `EGBrqLDVRXyCMQbszujAjA` binds three variables; they still hold the old
cool-grey values until they are remapped (section 11, row 11):

| Token (role) | Brand value | Website variable | Figma variable (old value) | Used for |
|---|---|---|---|---|
| `color.bg.board` | `#F5F1EA` | `--ivory` | `VariableID:3:3` (`#F5F6F7`) | Board / page background |
| `color.text.primary` | `#24211E` | `--ink` | `VariableID:3:5` (`#20252A`) | Card titles, headings |
| `color.text.secondary` | `#5D5952` | `--grey2` | `VariableID:3:6` (`#59656D`) | Arabic lines, captions, meta |
| `color.surface.travertine` | `#E7DDCC` | `--trav` | none | Alternating bands, caption band hairline (`--trav2` `#D8CAB2`) |
| `color.accent.bronze` | `#9C7A4D` | `--bronze` | none | Hairlines and focus rings only; never a material in renders |

- The variable **names** and collection name were not read (Figma MCP limit reached on 7 Dec 2026);
  the role names above are ours. Read them with `get_variable_defs` when the budget allows and
  rename the table, never the Figma variables, unless Hafez asks.
- The Social Kit file `EDv3coZ26H0L5QogP5QrDE` has **no local variables, text styles, paint
  styles or effect styles**: every value there is hard-coded. New work in that file must bind to
  the tokens above (copy the variables in or publish the review file as a library).
- Never add a hex value outside 1.1 and 13.2.

### 1.2 Typography

Decided 8 Dec 2026: the website's families everywhere. Arabic applies to all work, existing
boards included; the English families apply to new work, and files delivered before 8 Dec 2026
(the 46 portfolio images, the 6 Dec reel covers) stay as they are.

| Role | Family / style | Size (on 1280-wide card / 2752-wide board) | Where |
|---|---|---|---|
| Display / headline (EN) | Plus Jakarta Sans Light (300), line-height 1.08, letter-spacing −0.025em | 80 (board headline), 64 (section titles) | Boards, portfolio pages, covers |
| Label / brand line (EN) | Plus Jakarta Sans SemiBold (600) | 28–30, uppercase for brand line | Card `Title`, board brand line |
| Body (EN) | Inter Light or Regular (300/400), 1.65 | 22–28 | Subheading, footer, caption lines |
| Arabic heading | Cairo SemiBold (600), line-height 1.4 | 30–64 | Arabic titles |
| Arabic body | Tajawal Regular (400), 1.85 | 26–31 | Card `Arabic` line, Arabic brief |

No letter-spacing on Arabic. Before 8 Dec 2026 the files used Cormorant Garamond, Manrope,
Montserrat and Noto Sans Arabic; don't add those to new work. Check the exact style strings with
`figma.listAvailableFontsAsync()` (Inter uses `"Semi Bold"` with a space) and load every font
with `figma.loadFontAsync` before editing text.

### 1.3 Image caption band (8K portfolio exports)

The 46 portfolio images delivered on 6 Dec 2026 carry an English caption band **below** the
image (never over it, so the sign and design stay uncovered):

| Element | Spec at 3840 px width (×2 for 7680) |
|---|---|
| Band | height 330 px, fill `#F5F5F3`, 2 px hairline `#E1E1DE` at the seam |
| Line 1 | `CATEGORY · LOCATION, EMIRATE`, Montserrat 600, 40 px, tracking +8 px, `#696E73` |
| Line 2 | Project name, Cormorant Garamond 500, 112 px, `#1C1F22` |
| Line 3 | `Built-up area ≈ 9,800 sq ft` (villas) / `Area ≈ …` / `Landscape area ≈ …`, Montserrat 400, 40 px, `#696E73` |
| Right block | `DESIGN & BUILD · INVERSE GROUP` Montserrat 600 34 px `#1C1F22`; tagline in quotes, Cormorant 400 54 px `#696E73` |
| Margins | 3 % of width |

**Rule from 8 Dec 2026 (new exports):** band `#F5F1EA` with a 2 px `#D8CAB2` hairline, project
name in Plus Jakarta Sans Light `#24211E`, category / area / brand lines in Inter `#5D5952`, any
Arabic line in Tajawal. Keep the layout. The 46 images already delivered keep their band.

### 1.4 Image finishing values (`social-studio/scripts/enhance_8k.py`)

| Flag | Default | Rule |
|---|---|---|
| `--sharpen` | 1.0 | keep |
| `--contrast` | 0.06 | keep |
| `--warmth` | 0 (was 0.008 until 8 Dec 2026) | keep 0: any value pushes red up and blue down, the yellow "AI" cast the brand rejects (section 6.2) |
| `--grain` | 0.6 | keep |

### 1.5 Proposed token file (not yet in the repo)

When code needs these values (caption band, future website), add
`social-studio/design/tokens.json` in W3C Design Tokens format and read it from scripts instead of
hard-coding colours:

```json
{
  "color": {
    "bg-board": {
      "$type": "color",
      "$value": "#F5F1EA"
    },
    "text-primary": {
      "$type": "color",
      "$value": "#24211E"
    },
    "text-secondary": {
      "$type": "color",
      "$value": "#5D5952"
    },
    "travertine": {
      "$type": "color",
      "$value": "#E7DDCC"
    },
    "bronze": {
      "$type": "color",
      "$value": "#9C7A4D"
    }
  },
  "font": {
    "display": {
      "$type": "fontFamily",
      "$value": "Plus Jakarta Sans"
    },
    "ui": {
      "$type": "fontFamily",
      "$value": "Inter"
    },
    "arabic-display": {
      "$type": "fontFamily",
      "$value": "Cairo"
    },
    "arabic": {
      "$type": "fontFamily",
      "$value": "Tajawal"
    }
  },
  "space": {
    "board-padding": {
      "$type": "dimension",
      "$value": "64px"
    },
    "card-gap": {
      "$type": "dimension",
      "$value": "64px"
    }
  }
}
```

---

## 2. Component library

There are no code components. The reusable pieces are Figma components and frames, plus the
Python scripts (section 7).

### 2.1 `Review / Concept Card` (Figma, file `EGBrqLDVRXyCMQbszujAjA`, node `3:12`)

```
Review / Concept Card            1280 × 872
├── Artwork   (rounded-rectangle) 1280 × 720   image fill, set via imageHash
└── Caption   (frame, y 736)      1280 × 136
    ├── Title         text  ← component property  Title#3:0   (target Plus Jakarta Sans SemiBold 30; Manrope until remapped)
    └── Arabic title  text  ← component property  Arabic#3:1  (target Tajawal Regular 26; Noto Sans Arabic until remapped)
```

- Always place **instances**; never detach. Set text through properties:

```js
inst.setProperties({ "Title#3:0": "E01 / The Travertine Residence",
                     "Arabic#3:1": "فيلا · دبي هيلز إستيت، دبي · 9,800 قدم مربع" });
```

- Title format: `<ID> / <Project name>` (IDs: `E01–E06` reworked villas, `N01–N10` new villas,
  `R01–R10` restaurants, `O01–O10` offices, `L01–L10` night landscapes).
- Arabic line format: `<category> · <location> · <area> قدم مربع`. Write **"قدم مربع"**, not
  `قدم²`: the superscript breaks right-to-left ordering in Figma.
- Image fill: 16:9 clean image (no caption band), `scaleMode: "FILL"`.

### 2.2 Board layouts (same file)

| Page | Board node | Layout |
|---|---|---|
| `Review & High-Resolution Exports` (`0:1`) | `3:17` "INVERSE GROUP / Six Neutral Daylight Concepts" | Vertical auto-layout, padding 64, gap 64; header frame `3:18`; rows of 2 cards, gap 64; footer text `3:56` |
| `Portfolio — 46 Concepts` (`21:26`) | `21:27` | Same header (cloned), gap 96 between sections; sections `21:33` Existing villas, `21:68` New villas, `21:125` Restaurants, `21:182` Offices, `21:239` Night landscapes |

### 2.3 Social Kit (file `EDv3coZ26H0L5QogP5QrDE`, page `Social Kit`)

| Set | Nodes | Size | Layers |
|---|---|---|---|
| Feed posts 01–12 | `1:3`, `1:11` … `1:91` (step 8) | 1080 × 1350 (4:5) | 5 each |
| Reel covers / Stories 01–12 | `1:100`, `1:108` … `1:188` (step 8) | 1080 × 1920 | 5 each |
| Carousel cover | `1:197` | 1080 × 1350 | 4 |

These are plain frames, not components. **Rule:** before making more, turn the post and the
cover into components (`Social / Feed Post`, `Social / Reel Cover`) with text properties for
title, category and the *Concept* label, and bind colours to the tokens in section 1.

### 2.4 Code Connect

Not applicable: Code Connect maps Figma components to UI code components, and this repo has
none. Revisit only if the website code lands here.

---

## 3. Frameworks and libraries

| Layer | What | Notes |
|---|---|---|
| Language | Python 3.10+ | `social-studio/requirements.txt` |
| Imaging | Pillow ≥ 10, numpy ≥ 1.24, tifffile (16-bit TIFF masters) | |
| Video / audio | ffmpeg (system) | `make_reel.py`, `make_reel_beats.py`, `make_music.py` |
| AI upscale (optional) | `realesrgan-ncnn-vulkan` on PATH | last release 2022; still works |
| Prompt generation | `anthropic` ≥ 2.17 (brings `pydantic`), model `claude-opus-5-5` | `scripts/claude_prompt_generator.py` |
| Orchestration | `social-studio/run_all.sh` | no bundler, no build step |
| Image generation | Higgsfield MCP: `gpt_image_2_6` (default, best sign text, 3840 px max), `nano_banana_2` (5504 × 3072 at "4k", best photographic look; **deprecated by Google in Oct 2026 → move to `nano_banana_2_1`**), `seedream_v4_5` (≈ 5K, weak at following sign instructions) | |
| Video generation | Higgsfield `magi_2` (Sand AI MAGI-2): 1080p, 25 fps, 4–30 s (5 s default), image-to-video, native audio **on by default** | hosted, paid; full model is not open weights (only the Apache-2.0 Preview is) |
| Higgsfield defaults to avoid | `model: "auto"` gives GPT Image 2.6 at quality `low`, `1k`; the default video model is Seedance 2.5, not MAGI-2 | always pin the model id, quality and resolution |
| Design | Figma MCP remote server `https://mcp.figma.com/mcp` | section 8 |
| Not available | OpenAI Sora (app closed 26 Apr 2026, API 24 Sep 2026); Rerender AI has no MCP connector | |

---

## 4. Asset management

### 4.1 Folders and naming

```
social-studio/
├── input/        downloaded renders (git-ignored except .gitkeep)
├── output/       masters, exports, reels (git-ignored)
├── prompts/      shots.json + per-tool prompt files + dated manifests
│   ├── renders_YYYY-MM-DD.json   id, Higgsfield job id, width, height, CDN url
│   └── clips_YYYY-MM-DD.json     clip job ids + urls, hero shots, reel urls, loudness, Figma link
└── music/        inverse_luxe.m4a (original, royalty-free) + TRENDING.md
```

- Shot ids: `NN-category-slug` (`01-arch-hero-dusk`). New shots are appended by
  `claude_prompt_generator.py`; never renumber.
- Output names: `<stem>_8K.jpg`, `<stem>_8K_master.tif`, `<stem>_IG_feed_4x5.jpg`, … (see 6.3).
- Delivered file names: letters, digits, spaces and `. _ -` only (`Ember and Oak`, not
  `Ember & Oak`).
- Every generation batch gets a dated manifest in `prompts/`; binaries never go into git.

### 4.2 Where binaries live

| Asset | Host |
|---|---|
| Generated images / clips | Higgsfield CDN `d8j0ntlcm91z4.cloudfront.net/...` (URLs in manifests) |
| Uploaded files, zips, reels | Higgsfield storage `d2ol7oe51mr4n9.cloudfront.net/...` |
| 8K portfolio (6 Dec 2026) | five zips on Higgsfield storage, one per category |
| Figma | images capped at 4096 px (see 8.4) |

### 4.3 Resolution rules

- Generation engines top out below 8K (GPT Image 2.6: 3840 px; Nano Banana 2: 5504 × 3072).
  8K (7680 × 4320) is reached by upscaling; say so to the client.
- Current 8K method (used for the 46 portfolio images): crop to exact 16:9 → Lanczos to
  7680 × 4320 + unsharp mask (r 1.2, 60 %, t 2) → blend 50/50 with Real-ESRGAN
  `realesr-general-x4v3` run on the half-size image and resized to 7680 × 4320.
- Instagram stores at most 1080 px wide; 8K files are for print, archive and the website.

---

## 5. Icon and logo system

- There is no icon set. The only mark is the **official INVERSE GROUP logo**: the `IN` monogram
  (a crystal-cut bar `I` and an arched `n`) in gold on a black geometric medallion with a copper
  ring, with `INVERSE GROUP` and `INTO LUXURY` beneath (`black_logo_final_2.png`, sent by Hafez on
  8 Dec 2026). Print master: `inverse-group-245x75cm-print.pdf`; layered A4 artwork:
  `Inverse_Group_A4_Layered.psd` (both on Drive).
- **Decided 8 Dec 2026:** the official artwork is used exactly as supplied, gold included. Never
  recolour, redraw, re-letter, crop into or restyle it.
- **AI never draws the logo.** Generate the sign surface blank (plinth, wall panel, black inset,
  glass panel) with no letters, then composite the official artwork onto it in perspective, at
  full resolution. AI also never invents gold, brass or champagne materials elsewhere in the
  image and never adds a yellow cast.
- The brushed-stainless Higgsfield reference `6772aae1-6722-45a9-aa49-8cde688e2be2` and the AI-made
  stainless signs belong to the 6 Dec 2026 batch; don't use them for new work.
- Every image still gets a **different sign placement and a different tagline** (low travertine
  plinth by the path, planter wall, black inset by the pool, glass panel, timber post). The sign
  must not block the facade or entrance.
- QC every composite at full resolution: one logo only, perspective and scale right, edges
  clean, tagline spelled exactly as approved.

---

## 6. Styling approach (images, not CSS)

### 6.1 Prompt "look" blocks

Use one of these verbatim at the end of every image prompt:

```text
DAY:   Real architectural photography, full-frame camera, 24mm tilt-shift lens, straight verticals,
       ultra-sharp fine detail, crisp neutral daylight, true-to-life colours, neutral white balance
       (5500K). No yellow, golden or orange colour cast, no gold or brass materials, no oversaturation,
       no HDR glow, no CGI look. Natural greens, clean sky.
INT:   Real interior architectural photography, full-frame camera, 20mm lens, two-point perspective,
       straight verticals, balanced daylight and neutral artificial light, neutral white balance.
       No yellow, golden or orange colour cast, no gold or brass materials, no CGI look. No people.
NIGHT (social only; never on the website): Real architectural night photography at blue hour, tripod, long exposure, deep natural blue sky,
       realistic neutral warm-white (3000K) architectural LED lighting, subtle and balanced, pool water
       lit clean turquoise-white. No yellow, orange or golden cast, no gold or brass, no blown-out glow.
```

`social-studio/prompts/shots.json` also defines `realism_suffix` (still images) and
`video_suffix` (motion); keep using them for the shot library.

### 6.2 Brand colour rules

1. Neutral white balance: 5500K by day, 3000K LEDs at night. No yellow/golden/orange cast.
2. No AI-made gold, brass or champagne finishes on signs, materials or hero details. The only
   gold is the official logo artwork, composited as supplied (section 5).
3. Real materials only: travertine, limestone, basalt, white plaster, oak, stainless steel, glass.
4. Resolved 8 Dec 2026 under decision 4 (13.3): `shots.json` no longer asks for golden hour,
   sunset orange skies, brass, bronze or 2700K light (shots 01, 04–08, 10–12 now use neutral
   5500K daylight, 3000K warm-white at night, stainless or blackened steel, black frames), the
   realism suffix bans gold, brass, bronze, logos and lettering, and `--warmth` defaults to 0.
   Shot ids stay as they were (`04-int-living-golden` keeps its name).
5. **Website: daylight only** (decided 8 Dec 2026). Night images (L01–L10, the C10 shot in V05)
   and any LED-lit or neon look never go on the website; social posts may keep blue hour.
6. Bronze `#9C7A4D` is a UI colour (hairlines, focus rings), never a material in renders.

### 6.3 Platform exports ("responsive" rules)

Composition is responsive through multi-aspect exports with `--focus x,y` crops. Corrected
presets (from the 7 Dec 2026 research; *changes often*):

| Export | Current in `enhance_8k.py` | Rule |
|---|---|---|
| IG feed | `IG_feed_4x5` 1440 × 1800 | Use **1080 × 1350** JPEG sRGB ≤ 8 MB (Meta's publishing API caps width at 1440 and ratio at 4:5) |
| IG in-app post | none | **Add** 3:4 **1080 × 1440** (fits the 3:4 profile grid exactly) |
| IG square | `IG_square` 1440 × 1440 | Avoid for architecture: the 3:4 grid hides 25 % of the width |
| Story / Reel cover | `story_9x16` 2160 × 3840 | Use **1080 × 1920**; keep the title inside y 285–1635 (survives the 3:4 grid and 4:5 feed crops) |
| LinkedIn | `linkedin_16x9` 3840 × 2160 | Use **1920 × 1080** JPEG ≤ 5 MB, plus 1080 × 1350 or 1200 × 1200 |
| TikTok photo mode | none | 1080 × 1920 JPEG ≤ 20 MB |
| Carousel | none | All slides take the first slide's ratio; pad horizontal images instead of cropping |

**Text safe box for all vertical video** (overlap of Meta, TikTok and YouTube ad safe zones):
x 120–888, y 288–1248 on 1080 × 1920 (x 240–1776, y 576–2496 on 2160 × 3840). There are no
official organic safe zones; these come from ad specs.

```python
# enhance_8k.py: target presets after the fix
SOCIAL = {
    "IG_feed_4x5":   (1080, 1350),
    "IG_grid_3x4":   (1080, 1440),
    "story_9x16":    (1080, 1920),
    "linkedin_16x9": (1920, 1080),
    "linkedin_4x5":  (1080, 1350),
}
```

### 6.4 Video and audio rules

| Setting | Rule |
|---|---|
| Frame rate | Keep each source's native rate: MAGI-2 clips are **25 fps** → **25p**; the V01–V05 films are **24 fps** → **24p**. Never mix 24 and 25 in one edit. A 30p timeline duplicates frames and judders on camera moves. |
| Clip audio | MAGI-2 generates sound by default: request clips with audio off (or strip it) before laying the music bed, and normalise the final mix, not the music stem |
| Codec | H.264 High, yuv420p, BT.709 SDR, `+faststart`, constant frame rate (`-fps_mode cfr`), keyframe every 2 s (`-g 50` at 25p) |
| Colour matrix | Convert RGB → YUV with `scale=…:out_color_matrix=bt709:out_range=tv` **and** tag the file BT.709. ffmpeg's default is BT.601 and untagged; phones then show greens darker, pool turquoise off by up to 13 levels and terracotta pushed toward orange |
| Still-image motion | Sub-pixel `perspective` (cubic) on a 2× frame, then Lanczos down. Never `zoompan`: it snaps to whole pixels and jitters (0.3 px vs 0.02 px measured 8 Dec 2026) |
| Intermediates | Lossless (`libx264 -qp 0`) so the picture is compressed once; shot and crossfade lengths in whole frames |
| Rate control | CRF 16–18 **with a cap**: `-maxrate 20M -bufsize 40M` (Meta Reels ≤ 25 Mbps, LinkedIn ≤ 30 Mbps) |
| Upload size | 1080 × 1920 everywhere; keep 2160 × 3840 only as an archive (Meta's API rejects width > 1920) |
| Loudness | −14 LUFS integrated, **true peak −2 dBTP**, measured on the **final mix** |
| Normaliser | two-pass `loudnorm` with `linear=true` (one pass = dynamic mode, which compresses the music) and an explicit `-ar 48000` |
| Audio codec | AAC 320 kbps, 48 kHz |

```bash
# pass 1: measure the final mix
ffmpeg -i reel_mix.wav -af loudnorm=I=-14:TP=-2:LRA=11:print_format=json -f null -
# pass 2: apply with the measured_* values, linear mode
ffmpeg -i reel_mix.wav -af "loudnorm=I=-14:TP=-2:LRA=11:measured_I=<I>:measured_TP=<TP>:\
measured_LRA=<LRA>:measured_thresh=<thresh>:offset=<offset>:linear=true" -ar 48000 reel_norm.wav
```

### 6.5 Camera motion (image-to-video)

Short distance (about half a metre), one constant speed with gentle ease in/out, a named real rig
(slider, dolly, gimbal, jib, drone), level horizon, rigid architecture, no new objects or people.
This is encoded in `shots.json → video_suffix` and appended to every motion prompt. Measure shake
in every clip and redo any with large motion.

---

## 7. Project structure

```
Inverse-group-website/
├── CLAUDE.md                       this file
└── social-studio/
    ├── README.md                   user guide (Egyptian Arabic)
    ├── run_all.sh                  fetch → 8K + exports → music → reels
    ├── requirements.txt
    ├── scripts/
    │   ├── fetch_renders.py        manifest → input/
    │   ├── enhance_8k.py           8K master, "de-AI" finish, platform exports
    │   ├── make_reel.py            Ken-Burns reel from stills, crossfades, loudnorm
    │   ├── make_reel_beats.py      beat-cut reel from MAGI-2 clips, 25p, cuts on the bar
    │   ├── make_music.py           original 118 BPM deep-house bed
    │   ├── claude_prompt_generator.py   new non-repeating shots via Claude API
    │   └── export_prompts.py       shots.json → ChatGPT / Midjourney / Rerender / video prompts
    ├── prompts/                    shot library, per-tool prompts, captions, manifests
    ├── music/
    ├── input/  output/             git-ignored
```

Where new work goes:

| New thing | Put it in |
|---|---|
| New shots | `claude_prompt_generator.py` → `prompts/shots.json`, then `export_prompts.py` |
| New platform size | `SOCIAL` dict in `enhance_8k.py` + the table in 6.3 |
| New batch of renders/clips | dated manifest `prompts/renders_YYYY-MM-DD.json` / `clips_YYYY-MM-DD.json` |
| Captions/hashtags | `prompts/CAPTIONS.md` (Arabic line + English line, *Concept* line, 3–5 hashtags, one CTA) |
| Tokens | `social-studio/design/tokens.json` (proposed, section 1.5) |
| Pipeline scripts not yet committed | see section 11 |

---

# MCP Servers

## Figma MCP server rules

### 8.1 Files

| File | Key | Contents |
|---|---|---|
| Review & portfolio | `EGBrqLDVRXyCMQbszujAjA` | tokens, `Review / Concept Card` (`3:12`), review board `3:17`, portfolio page `21:26` (46 cards) |
| Social Kit (Concept Visuals) | `EDv3coZ26H0L5QogP5QrDE` | 12 feed posts, 12 reel covers, carousel cover (no tokens) |

### 8.2 Budget and plan *(changes often)*

- The account is on the **Starter** plan. On 7 Dec 2026 the server answered "You've reached the
  Figma MCP tool call limit on the Starter plan". Figma's published limits: Starter / View-Collab
  seats **20 calls per month**; Professional Full or Dev seat **200 per day, 10 per minute**.
- Figma's docs list writing to the canvas (`use_figma`, `upload_assets` into files) for paid
  plans (Professional or above) with edit access, and a Full seat for files outside drafts. It
  worked on this Starter account on 6 Dec 2026, but do not count on it. Figma says canvas
  writing is free during the beta and will become a usage-based paid feature.
- Limits follow the **file's** plan, not the user's: a Professional seat working in a file owned
  by a Starter team gets Starter limits. Tools that spend Figma AI credits (`generate_image`)
  don't count toward the call limit but do spend credits; tell Hafez before using them.
- Check the live tool list at the start of a session; `create_design_system_rules` is an MCP
  prompt (not a tool) and `generate_figma_design` is offered to some clients only.
- Therefore: plan every Figma task in as few calls as possible, batch reads into one script, and
  tell Hafez before a task that needs more calls than remain. Recommend Professional + Full seat
  if Figma becomes part of the weekly workflow.

### 8.3 Required workflow

1. `create_session` with the file key and a one-line goal; pass the `sessionId` on every call.
2. Read: `get_metadata` (structure) → `get_screenshot` only for the nodes you must see
   (`enableBase64Response: true` when the shell has no network) → `download_assets` once for the
   raw source images (originals, not screenshots).
3. Before any `use_figma` write, load the `figma-use` skill; include `figma-use` in `skillNames`.
4. Write in one retry-safe script per step; return every created/changed node id.
5. Verify with **one** screenshot of the changed section.

### 8.4 Images in Figma

- Figma downsamples any image above **4096 px** on its longest side. Never use Figma as the 8K
  master; keep 8K files outside Figma and put 4K/clean versions in cards.
- `figma.createImageAsync(url)` is **not available** inside `use_figma`. Images enter through
  `upload_assets` (PNG/JPG/GIF/WebP, ≤ 10 MB each, ≤ 60 upload URLs per call, URLs expire in
  10 minutes) POSTed from an environment with network access (e.g. the Higgsfield sandbox).
- `upload_assets` `nodeIds` must be plain node ids (`22:211`), not instance sub-layers
  (`I21:36;3:13`). Pattern: create placeholder rectangles → upload into them → copy the
  `imageHash` into each card's `Artwork` → delete the placeholders.

```js
// copy uploaded images from placeholder rects into card artworks, then clean up
for (const [rectId, instId] of pairs) {
  const [r, inst] = await Promise.all([figma.getNodeByIdAsync(rectId), figma.getNodeByIdAsync(instId)]);
  const fill = r.fills.find(f => f.type === "IMAGE");
  const art = inst.findOne(n => n.name === "Artwork");
  art.fills = [{ type: "IMAGE", imageHash: fill.imageHash, scaleMode: "FILL" }];
}
(await figma.getNodeByIdAsync(holderId)).remove();
```

- Figma exports are capped around 32 megapixels; 8K UHD (33.2 MP) sits on that line. Export 8K
  from the pipeline, not from Figma.

### 8.5 Design rules inside Figma

- Use instances of `Review / Concept Card` for any image review; set text via properties.
- Bind fills to the token variables (section 1) with `setBoundVariableForPaint` (it returns a new paint:
  reassign it). No new hex values.
- Fonts: Plus Jakarta Sans and Inter (English), Cairo and Tajawal (Arabic), as in 1.2. Older
  boards keep their English fonts until someone asks to restyle them; Arabic moves to Tajawal.
- New pages go to the right of existing content, never at (0, 0); new boards are vertical
  auto-layout, padding 64, gap 64–96.

---

## 9. Image generation rules (Higgsfield)

- Pin the model and settings on every call: stills `gpt_image_2_6` with `quality: "high"`,
  `resolution: "4k"` (best sign text) or `nano_banana_2_1` with `resolution: "4k"` (most
  photographic); video `magi_2`. Never rely on `auto`.
- Edits of an existing render: pass the render as `image_references`; say what to keep, what to
  remove, and where the blank sign surface goes. Never ask the model for the logo or for gold
  lettering; composite the official artwork afterwards (section 5).
- Batch independent prompts with `generate_image_batch` (≤ 12), keep prompts in a sandbox JSON
  and pass `{"ref": "sandbox:/home/user/…#/requests"}` to avoid retyping.
- Typical cost seen on 6 Dec 2026: 3.25 credits per GPT Image 2.6 high 4K; the 46-image batch
  with fixes used about 313 credits. Check `balance` before large batches.
- QC every image: contact sheet, then full-resolution crops of each sign; regenerate failures
  (garbled text, extra paragraphs from the prompt, wrong monogram, sign covering the facade).

---

## 10. Content, labelling and compliance rules

Not legal advice; based on sources checked on 7 Dec 2026 *(changes often)*.

1. **Label in layers.** *Concept* alone says the project isn't built; it does not say AI was
    used and does not replace the platform toggle. For every realistic AI still or clip:

    1. Turn on the platform's AI label (item 2): mandatory, part of the publishing checklist.
    2. Put small readable on-image text in a fixed corner: `AI-generated concept visual`.
    3. Make it the first caption line (before "more"): `AI-generated concept visual. Design
        study, not a completed project.` / «تصوّر تصميمي مُولَّد بالذكاء الاصطناعي، مش مشروع منفّذ».
    4. Keep C2PA/IPTC metadata where possible, but assume upscaling, Figma and re-encoding strip
        it, so never rely on automatic detection.

    For a human-designed 3D model enhanced with AI: `Design concept, AI-assisted visualisation.
    For illustration only; final design, materials and finishes may differ.` For real photos:
    `Completed project, actual photo.` The wording is suggested practice, not legal text.

2. **Platform AI labels are required for realistic stills and video:**

    - Instagram / Facebook: from **2 Dec 2026**, photorealistic AI images (not only video) must
        be disclosed with the AI label setting; unlabelled posts lose recommendation reach, and
        repeat cases can make the whole account ineligible for recommendations.
    - TikTok: turn on "AI-generated content" for realistic AI posts; C2PA-tagged files are
        auto-labelled. For ads, use the AIGC disclaimer, and set the organic label before
        boosting a post as a Spark Ad.
    - YouTube Shorts: use the "AI use" (altered or synthetic content) disclosure in Studio.
    - LinkedIn: no disclosure switch; it only shows a C2PA "CR" icon when the metadata survives.

3. **Landmarks:** Emaar's asset-usage policy forbids using its landmarks (Burj Khalifa, Dubai
    Mall) in advertising without prior written permission, including computer-generated images.
    Several renders show the Burj Khalifa skyline (e.g. N03, N10, O01, O09). Remove the landmark
    or get permission before using them in ads.

4. **Community names** (Dubai Hills Estate, Palm Jumeirah, Emirates Hills…): fine as a location
    line, but never next to prices, "for sale" or availability wording: that reads as a property
    ad, which needs a Trakheesi permit from Dubai Land Department.

5. **UAE media law:** no AI depiction of national symbols or public figures without approval, no
    Emirati national dress in promotional AI images, no misleading claims (present concepts as
    concepts), and, as a precaution, no alcohol in restaurant renders. Since 1 Feb 2026 the
    Advertiser Permit (National Media Authority) is mandatory; it is issued to individuals, the
    owner promoting his own company is exempt, and staff or hired creators posting promotional
    content likely need one.

6. **Music:** trending songs are added inside the app only; files carry the original
    `inverse_luxe` track or no music.

7. **Real project media** (e.g. the Jumeirah Clinic photos and clips): publish labelled
    `Completed project, actual photo.` only after the client's written consent, and show the
    client's name only if they approve it.

---

## 11. Known gaps and inconsistencies (fix or confirm)

| # | Gap | Action |
|---|---|---|
| 1 | The 9:16 outpaint step and the 8K + caption-band pipeline used on 6 Dec 2026 are **not committed**; the originals were lost with a temporary Higgsfield sandbox. The beat-cut reel is rebuilt as `make_reel_beats.py` (8 Dec 2026) | Rewrite and commit `extend_9x16.py`, `finalize_8k.py`, `caption.py` |
| 2 | ~~README says Reels are 4K 2160 × 3840~~ | **Done 8 Dec 2026:** `make_reel.py` and README now default to 1080 × 1920; 4K is an archive copy |
| 3 | `clips_2026-12-06.json` says −14 LUFS; measured −13.6 | Acceptable (±0.5 LU). `make_reel.py` now uses two-pass linear and prints the final measurement |
| 4 | ~~Clip Reel of 6 Dec 2026 encoded at 30 fps~~: measured on 8 Dec 2026, it was already 25p (867 frames). Its real faults: every bar rounded to 51 frames, so cuts drifted up to 92 ms behind the beat; untagged colour; 96 kHz audio | **Done 8 Dec 2026:** re-exported with `make_reel_beats.py` (cuts within 18 ms, BT.709, 48 kHz, −13.9 LUFS / −5.3 dBTP); new URLs in `clips_2026-12-06.json` → `reel.urls`, old ones in `reel.urls_superseded` |
| 5 | `enhance_8k.py` export sizes oversized (6.3) | Apply the corrected export presets (warmth already 0 since 8 Dec 2026) |
| 6 | ~~`shots.json` golden/brass/sunset prompts conflict with brand colour rules~~ | **Done 8 Dec 2026** (6.2 item 4) |
| 7 | Nano Banana 2 deprecated (Oct 2026) | Use `nano_banana_2_1` for new work |
| 8 | Social Kit file has no tokens or components | Section 2.3 |
| 9 | Figma variable names unknown | Read with `get_variable_defs` when budget allows |
| 10 | ~~Repo name says "website" but holds only `social-studio/`~~ | **Decided 8 Dec 2026:** the website will live in this repo (section 13.1) |
| 11 | Figma review variables and the Concept Card still hold the old values; the remap failed on 8 Dec 2026 because the Starter MCP limit was still reached | When the limit resets or the plan is upgraded: `VariableID:3:3` → `#F5F1EA`, `3:5` → `#24211E`, `3:6` → `#5D5952`; card `Title` → Plus Jakarta Sans SemiBold, `Arabic title` → Tajawal Regular. One `use_figma` call |
| 12 | Caption-band and sign-composite scripts don't exist yet in the repo | Write them with the 8 Dec rules (1.3, section 5) when the caption pipeline is rebuilt (row 1) |

---

## 12. Open questions to settle by test (not by assumption)

| # | Test | Why |
|---|---|---|
| 1 | Upload a 25p Reel to Instagram | Help Center says ≥ 30 fps; the API accepts 23–60 |
| 2 | Upload the same Reel at 2160 × 3840 to Instagram, TikTok and Shorts and compare delivered quality | No source shows any of them serving vertical video above 1080p |
| 3 | Post a 2160 × 3840 video on LinkedIn | Published max is 4096 × 2304; orientation handling unknown |
| 4 | Export an 8K frame through Figma's REST API | Cap is 32 MP; 8K UHD is 33.2 MP |
| 5 | `upload_assets` with an image larger than 4096 px | Confirm silent downscale vs rejection |

Every rule above is one of three kinds: an **official limit** (platform or Figma documentation),
an **internal convention** (brand rules, naming, layouts), or **pending a test** (this table).
Date of last verification: **7 Dec 2026**.

---

## 13. Website (inversegroup.ae) and brand alignment

Added 8 Dec 2026 from the "Inverse Group Master Reference" PDF (6 Dec 2026, 29 pages), which
summarises Hafez's final website document («الوثيقة المرجعية الموحدة والنهائية لمشروع موقع Inverse
Group وInverse Home»). **That document wins any conflict on the website.** On 8 Dec 2026 Hafez
approved one brand system for the website and social work; 13.3 records the decisions.

### 13.1 Status

| Item | Value |
|---|---|
| Version | v5 built (private Claude artifact preview); v6 planned, phase A awaiting approval |
| Stack | Four files, no framework, no build step: `index.html`, `style.css`, `script.js`, `README.md`, plus `img/` (WebP 800/1600), `vid/` (H.264 MP4 + WebP poster), `assets/` (logos 96/192/512, never edited) |
| Target repo | `HafezKamal/Inverse-Group-Website`: GitHub names are case-insensitive, so this is **this repository**. **Decided 8 Dec 2026:** the website lives here. Proposed layout: a separate branch `site` with the four files at its root and GitHub Pages serving that branch, so `social-studio/` stays out of the published site. Nothing is pushed yet; the push, Pages and the domain each still need a separate yes. The repo is public. |
| Live site | `inversegroup.ae` untouched; `noindex` stays until launch |
| WhatsApp | +971 54 232 5640 (decided 8 Dec 2026); v5 still shows 5637 until v6 |

### 13.2 Website tokens (from v5 `style.css`)

| Token | Light | Dark | Use |
|---|---|---|---|
| `--ivory` | `#F5F1EA` | `#16130F` | page background |
| `--ivory2` | `#FBF8F3` | `#1E1A16` | lighter background |
| `--trav` / `--trav2` | `#E7DDCC` / `#D8CAB2` | `#221D18` / `#2C251E` | travertine bands |
| `--grey` / `--grey2` | `#8B867E` / `#5D5952` | `#A39886` / `#BDB09C` | muted / secondary text |
| `--ink` | `#24211E` | `#EFE7DA` | main text |
| `--walnut` | `#5B3F2C` | | walnut accent |
| `--bronze` / `--bronze2` | `#9C7A4D` / `#C4A574` | | hairlines, focus ring |
| `--night` / `--night2` | `#1C1713` / `#2A221C` | | Inverse Home dark section |

Type: Arabic headings Cairo 600 (line-height 1.4, no letter-spacing), Arabic body Tajawal 400
17.5/1.85; English headings Plus Jakarta Sans 300 (1.08, −0.025em), English body Inter 300
17/1.65. Layout: `--wrap` 1240px, `--pad` max(5vw, 20px), `--hdr` 76px, one easing
`--ease: cubic-bezier(.2,.7,.2,1)`, every motion stops under `prefers-reduced-motion`.

Website rules: Quiet Luxury (travertine, matte finishes, warm light wood, espresso-brown glass);
**daylight only, no night scenes, no neon or hidden-LED look**; every render labelled "Concept
render"; never "1999" and no unverified figures, client names or awards; header = logo + menu
icon only; every string in English and Arabic; logos used unmodified.

### 13.3 Brand decisions (approved by Hafez, 8 Dec 2026)

| # | Decision | Now written in |
|---|---|---|
| 1 | Arabic type is Cairo + Tajawal everywhere | 1.2, 8.5 |
| 2 | English type is Plus Jakarta Sans + Inter for new work; files delivered before 8 Dec stay as they are | 1.2, 1.3 |
| 3 | The website palette is the brand palette; the Figma review variables are remapped to it | 1.1, 1.5, section 11 row 11 |
| 4 | The official gold-on-black logo is used exactly as supplied; AI never draws it, never invents gold, brass or champagne materials and never adds a yellow cast | 5, 6.2, 9; `shots.json`, `enhance_8k.py` |
| 5 | The website is daylight only; social may keep blue hour | 6.1, 6.2 |
| 6 | Each video source keeps its native frame rate (MAGI-2 25 fps, V01–V05 24 fps); never mix 24 and 25 | 0, 6.4 |
| 7 | Bronze is a UI colour only | 1.1, 6.2 |
| 8 | Jumeirah Clinic photos and clips may go on the site as "Completed project" after the client's written consent | 10 (item 7) |
| 9 | The website lives in this repo; the push, Pages and the domain still need a separate yes | 13.1 |
| 10 | The WhatsApp number is +971 54 232 5640 for the website and quotations | 13.1 |

**WhatsApp (decided 8 Dec 2026):** +971 54 232 5640 for the website and quotations. The v5 site
still shows +971 54 232 5637; v6 must switch every link and the prefilled WhatsApp message to 5640.
