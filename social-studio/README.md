# Inverse Group — Social Studio

أداة بتجهز صور ومقاطع **Inverse Group** للسوشيال ميديا (أركيتكتشر، إنتيرير، لاندسكيب، سويمينج بول):
برومبتات لقطات كل واحدة مختلفة عن التانية، ماستر **8K**، مقاسات جاهزة لكل منصة،
فينيش يشيل لمسة الـ AI المصطنعة، وريلز **4K** بموسيقى.

> ⚠️ **الصور والكليبات اللي في المشروع ده كونسبت (concept visuals) اتعملت بالـ AI** — مش تصوير
> لمشاريع متنفذة. سيب كلمة *Concept* على البوست لحد ما تستبدلها بتصوير مشروع حقيقي.
> الكابشنز والهاشتاجات جاهزة في [`prompts/CAPTIONS.md`](prompts/CAPTIONS.md).

```
social-studio/
├── prompts/
│   ├── shots.json                  مكتبة اللقطات (12 لقطة، والمكتبة بتكبر مع Claude)
│   ├── PROMPTS_chatgpt.md          نفس البرومبتات جاهزة لـ ChatGPT
│   ├── PROMPTS_midjourney.md       ... لـ Midjourney
│   ├── PROMPTS_rerender.md         ... لـ Rerender AI (على موديل الـ 3D بتاعك)
│   ├── PROMPTS_video.md            برومبت حركة لكل صورة (image-to-video)
│   └── renders_2026-12-06.json     لينكات الـ 12 صورة اللي اتولدت النهارده
├── scripts/
│   ├── fetch_renders.py            بينزّل الصور في input/
│   ├── enhance_8k.py               ماستر 8K + فينيش + مقاسات السوشيال
│   ├── make_music.py               تراك موسيقى أصلي من غير حقوق
│   ├── make_reel.py                ريل 9:16 بحركة كاميرا وترانزيشنز وموسيقى
│   ├── make_reel_beats.py          ريل من كليبات الفيديو مقطوع على البيت، 25fps
│   ├── claude_prompt_generator.py  Claude بيكتب لقطات جديدة مش متكررة
│   └── export_prompts.py           بيحوّل shots.json لبرومبتات لكل أداة
├── music/                          التراك + TRENDING.md (الأغاني الترند)
└── run_all.sh                      كل الخطوات مرة واحدة
```

## التشغيل (على جهازك)

محتاج Python 3.10+ و ffmpeg.

```bash
cd social-studio
pip install -r requirements.txt
./run_all.sh
```

الخطوات اللي بيعملها `run_all.sh`:
1. بينزّل الـ 12 صورة (4K من Higgsfield) في `input/`
2. بيعمل لكل صورة ماستر 8K وكل المقاسات في `output/`
3. بيعمل التراك لو مش موجود
4. بيطلّع ريلين: `output/inverse_reel_1080.mp4` (1080×1920، ده اللي بيترفع) و `output/inverse_reel_4k_archive.mp4` (2160×3840 للأرشيف بس)

## اللي بيطلع لكل صورة

| الملف | المقاس | لإيه |
|---|---|---|
| `_8K_master.tif` | 6144×7680 (4:5) أو 4320×7680 (9:16)، 16-bit | أرشيف، طباعة، الويبسايت |
| `_8K.jpg` | نفس المقاس، كواليتي 100، 4:4:4 | مصدر الريلز والمونتاج |
| `_IG_feed_4x5.jpg` | 1440×1800 | بوست إنستجرام، أعلى كواليتي بيقبلها |
| `_IG_square.jpg` | 1440×1440 | كاروسيل مربع |
| `_story_9x16.jpg` | 2160×3840 | ستوري، غلاف ريل، تيك توك |
| `_linkedin_16x9.jpg` | 3840×2160 | لينكدإن، يوتيوب، الويبسايت |

القص من النص. لو الموضوع المهم مش في النص: `--focus 0.3,0.5` (x,y من 0 لـ 1).

### إزاي الـ 8K بيطلع من غير بيكسلز
- **المصدر نفسه عالي الريزوليوشن**: الصور اتولدت بـ GPT Image 2.6 على أعلى كواليتي (max) وتير 4K
  (2560×3200 و 2160×3840).
- **التكبير على مراحل**: كل مرة ×1.5 بـ Lanczos مع sharpening خفيف. ده بيقلل الـ halos والبيكسلة
  عن إنك تكبر مرة واحدة.
- **تكبير بالـ AI بجد**: لو `realesrgan-ncnn-vulkan` متسطب
  ([Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN/releases))، السكريبت بيستخدمه لوحده يكبر ×4
  الأول، وبعدها Lanczos بيوصل لـ 8K بالظبط. بنفس الطريقة ينفع تكبر بـ Topaz Gigapixel أو Magnific
  قبل السكريبت.
- **ملحوظة مهمة**: إنستجرام بيعرض لحد 1440px، والريلز 1080×1920. يعني الـ 8K **مش** هيظهر 8K على
  الموبايل. فايدته إنه ماستر للطباعة والويبسايت، وإن الكاميرا في الريل تعمل زووم من غير ما الصورة تبوظ.

### إزاي بيشيل لمسة الـ AI
- **في البرومبت**: كاميرا وعدسة حقيقيين (Phase One، tilt-shift)، خامات بعيوبها الطبيعية (عروق الحجر،
  تجاعيد القماش، صدا الكورتن)، ضوء واحد واضح، وممنوع: CGI، بلاستيك، HDR halos، تشبع زيادة، نصوص.
- **في الفينيش** (`enhance_8k.py`):
  - S-curve خفيف
  - roll-off للهايلايتس، عشان الأبيض المحروق هو أول حاجة بتفضح الرندر
  - دفا بسيط في الألوان
  - **film grain** متركز في الميدتونز زي الفيلم الحقيقي، عشان الأسطح متبقاش ناعمة زي البلاستيك
- كل ده بيتظبط من الفلاجز: `--grain 0.6 --contrast 0.06 --warmth 0 --sharpen 1.0` (الـ warmth بقى 0 افتراضي عشان مفيش أي اصفرار)، و `0` بيقفل أي واحد.

## اللقطات — كل شوت غير التاني

| # | اللقطة | النوع | زاوية الكاميرا | الضوء |
|---|---|---|---|---|
| 01 | Hero الفيلا | Architecture | Low-angle، tilt-shift | Blue hour |
| 02 | فيلا Palm Jumeirah | Architecture | درون من فوق 90° | الصبح بدري |
| 03 | فينات الواجهة | Architecture / Detail | تيلي 200mm abstract | شمس الضهر |
| 04 | ليفينج دابل هايت | Interior | Eye-level wide | نور العصر محايد (5500K) |
| 05 | المطبخ | Interior | One-point symmetry | Overcast ناعم |
| 06 | غرفة النوم | Interior | 85mm f/1.8، DOF ضحل | الشروق |
| 07 | المجلس | Interior | Chiaroscuro | بالليل |
| 08 | Infinity pool | Swimming Pool | على مستوى المية | Blue hour (سوشيال بس) |
| 09 | البيسين | Swimming Pool | Over-under نص تحت المية | الضهر |
| 10 | الكورتيارد | Landscape | Three-quarter | نور العصر محايد (5500K) |
| 11 | ممر الجنينة | Landscape | Leading lines رأسي | بالليل |
| 12 | السلم الحلزوني | Architecture | Worm's-eye رأسي | Skylight |

### لقطات جديدة بـ Claude
```bash
pip install anthropic
ant auth login            # أو: export ANTHROPIC_API_KEY=...
python3 scripts/claude_prompt_generator.py --count 12
python3 scripts/claude_prompt_generator.py --count 6 --categories "Swimming Pool,Landscape" \
    --brief "Emirates Hills villa, Mediterranean-modern, olive and travertine"
python3 scripts/export_prompts.py     # يحدّث ملفات ChatGPT / Midjourney / Rerender
```
Claude بيشوف كل اللقطات اللي في المكتبة ويكتب لقطات جديدة بزوايا وإضاءة مختلفة. الموديل
`claude-opus-5-5`، والسكريبت بيرجع JSON متراجع على schema، وبيتضاف لـ `shots.json` على طول.

### الأدوات وإمتى تستخدم كل واحدة
| الأداة | إمتى | الملف |
|---|---|---|
| **Rerender AI** | عندك موديل 3D أو اسكتش لمشروع حقيقي وعايز تحافظ على التصميم بتاعك | `PROMPTS_rerender.md` |
| **ChatGPT / GPT Image** | كونسبت وموود بوردز بسرعة، وتعديلات بالكلام | `PROMPTS_chatgpt.md` |
| **Higgsfield (من Claude)** | GPT Image 2.6 بأعلى كواليتي 4K، وده اللي ولّد الـ 12 صورة | `shots.json` |
| **Midjourney** | ستايل سينمائي، و `--style raw` بيقلل لمسة الـ AI | `PROMPTS_midjourney.md` |
| **Figma** | ترتيب الكاروسيل واللوجو والتايبوجرافي فوق الصور الجاهزة | استخدم `_IG_feed_4x5.jpg` |

## اللي اتنفذ فعلياً في الجلسة دي

| الحاجة | التفاصيل |
|---|---|
| 12 صورة 4K | اتولدت على Higgsfield (GPT Image 2.6)، اللينكات في `prompts/renders_2026-12-06.json` |
| 12 نسخة 9:16 | العشر صور 4:5 اتمدّت لفوق وتحت بـ inpaint على Nano Banana 2، والأصل الحاد اترجّع مكانه بالظبط فوقها (مفيش إعادة رسم للتصميم)، و03 اتقصّت، و11 و12 كانوا 9:16 أصلاً |
| 12 كليب 5 ثواني 1080×1920 | MAGI-2، صوت مقفول، حركة كاميرا طبيعية (رِج حقيقي، مسافة قصيرة، سرعة ثابتة، ease in/out) |
| ريل 9:16 | قَطْع على البار (118 BPM): اللقطات الهيرو 2 بار واللقطات التفاصيل 1 بار، نسخة بموسيقى ونسخة من غيرها |
| ملف Figma | "Inverse Group — Social Kit (Concept Visuals)": 12 بوست 4:5 + 12 كفر 9:16 + غلاف كاروسيل |

**Rerender AI** مش متوصّل كـ connector في الجلسة دي، فالبرومبتات بتاعته جاهزة في
`prompts/PROMPTS_rerender.md` بس محدش شغّلها — ده اللي تستخدمه لما يبقى عندك موديل 3D لمشروع حقيقي.

### حركة الكاميرا — إزاي بتطلع طبيعية
الفرق الحقيقي مش في اسم الحركة، في الحاجات دي:
- **مسافة قصيرة**: "يتحرك نص متر" أحسن من "zoom in"، لإن الموديل بيبالغ في أي حركة مفتوحة.
- **سرعة واحدة**: سرعة ثابتة مع بداية ونهاية ناعمة، ومفيش speed ramp ولا تغيير اتجاه.
- **رِج حقيقي بالاسم**: slider، gimbal، jib، dolly، drone — الموديل بيقلّد فيزيا الرِج اللي بتسمّيه.
- **الأفق مستوي والرأسي رأسي**، و24 fps مع موشن بلور طبيعي.
- **منع صريح**: مفيش warping ولا morphing ولا أوبجكتس جديدة، والمبنى والفرش ثابتين.

كل ده مكتوب في `video_suffix` جوه `shots.json` وبيتحط ورا كل برومبت حركة أوتوماتيك.

## فيديو بحركة حقيقية من الصور (Image-to-Video)
ChatGPT مبقاش فيه توليد فيديو: OpenAI قفلت Sora (التطبيق في أبريل 2026 والـ API في سبتمبر 2026).
فالكليبات بتتعمل على أداة فيديو تانية (Higgsfield، Veo، Kling، Runway)، وChatGPT يفضل للصور والكابشنز.

[`prompts/PROMPTS_video.md`](prompts/PROMPTS_video.md) فيه لكل صورة لينكها وبرومبت حركة جاهز، وكل لقطة
بحركة كاميرا غير التانية (push-in، نزول درون، tracking، rack focus، orbit، طلوع من تحت المية، crane، ...).
ارفع الصورة كـ first frame، الصق البرومبت، 5 ثواني، 1080p.

## الريلز (من الصور الثابتة، من غير أي كريديت)
```bash
python3 scripts/make_reel.py                                   # 1080×1920، 25fps، بالتراك بتاعنا (ده اللي بيترفع)
python3 scripts/make_reel.py --res 2160x3840 --out output/reel_4k_archive.mp4   # نسخة أرشيف بس
python3 scripts/make_reel.py --music "" --out output/reel_nomusic.mp4   # تحط الصوت الترند من الأبلكيشن
python3 scripts/make_reel.py --shot 2.5 --xfade 0.5            # مونتاج أسرع
```
- كل لقطة ليها حركة كاميرا مختلفة: push-in، pull-out، pan يمين، pan شمال، tilt، drift، بسرعة ثابتة وبداية ونهاية ناعمين.
- الصورة بتترندر ×2 وبتتحرك بدقة أقل من البيكسل (perspective cubic) وبعدين بتصغر بـ Lanczos، فمفيش رعشة ولا shimmer.
  الـ zoompan القديم كان بيقفز بيكسل كامل كل فريم (رعشة 0.3 بيكسل)؛ دلوقتي 0.02 بيكسل.
- الكليبات الوسيطة lossless، فالصورة بتتضغط مرة واحدة بس.
- الترانزيشنز بتتغير: fade، smoothleft، fadeblack، smoothup، dissolve، slideleft، وكل لقطة وكل ترانزيشن عدد فريمات صحيح.
- فيديو: H.264 High، CRF 17 بسقف 20 Mbps (إنستجرام بيرفض أو بيضغط أي حاجة فوق 25)، 25fps ثابت، BT.709 (الألوان مبتصفرّش ولا الأخضر بيغمق)، keyframe كل ثانيتين.
- صوت: loudnorm على مرحلتين (linear) لـ -14 LUFS وtrue peak -2 dBTP، AAC 320k 48kHz، والسكريبت بيطبع القياس النهائي للملف.

## ريل الكليبات على البيت (Beat-cut)، وإعادة تصدير ريل 6 ديسمبر على 25fps
`make_reel_beats.py` بياخد كليبات MAGI-2 (1080×1920، 25fps) ويقطع على الـ bar بتاع المزيكا (118 BPM):
لقطات الهيرو بارين، والباقي بار واحد. الفريم ريت بيفضل 25 زي الكليبات، فمفيش فريم بيتكرر ولا حركة بتقطّع.
أماكن القطع بتتحسب من أول الريل وتتقرّب لأقرب فريم، فأقصى بُعد عن البيت نص فريم (20ms).

خطوات إعادة تصدير ريل 6 ديسمبر بالظبط:
```bash
cd social-studio
git pull                                     # برانش claude/social-media-design-8k-qr159l
python3 scripts/make_reel_beats.py --manifest prompts/clips_2026-12-06.json \
    --music music/inverse_luxe.m4a --out output/inverse_reel_2026-12-06_25p.mp4
ffprobe -v error -show_entries stream=r_frame_rate,nb_frames,color_space -of compact \
    output/inverse_reel_2026-12-06_25p.mp4
```
1. السكريبت بينزّل الـ 12 كليب من اللينكات اللي في المانيفست على `input/clips_2026-12-06/` (محتاج نت، ومش بينزّل تاني لو موجودين).
2. بيطلّع ملفين بنفس الصورة بالظبط: `inverse_reel_2026-12-06_25p.mp4` بالمزيكا، و`inverse_reel_2026-12-06_25p_nomusic.mp4` من غير صوت (للصوت الترند من الأبلكيشن).
3. اتأكد من اللي بيطبعه: **864 فريم = 34.560 ثانية، 17 بار**، والصوت النهائي **−14 LUFS (±0.5)** والـ true peak **−2 dBTP أو أقل**.
4. الـ ffprobe لازم يقول `r_frame_rate=25/1`، `nb_frames=864`، `color_space=bt709`.
5. ارفع الملفين (Higgsfield storage أو الدرايف)، وحط اللينكات الجديدة في `prompts/clips_2026-12-06.json` تحت `reel.urls`،
   وانقل القديمة لـ `reel.urls_superseded`، وحدّث `frames` و`duration_seconds` و`measured_loudness_LUFS` و`true_peak_dBTP`.
   (اتعمل ده يوم 8 ديسمبر 2026: اللينكات الجديدة موجودة في المانيفست.)
6. `git add prompts/clips_2026-12-06.json && git commit -m "6 Dec reel re-exported at 25p" && git push`
7. لما تنشر: شغّل زرار الـ AI label في كل منصة (شوف `CLAUDE.md` قسم 10).

الموسيقى والأغاني الترند: شوف [`music/TRENDING.md`](music/TRENDING.md).
