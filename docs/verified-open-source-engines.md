# Verified open-source engines (2026)

Engineering reference for the v3.1 skill suite. Prefer actively maintained projects with a clear license. This repository’s `scripts/` are original code; do not paste from unlicensed or non-commercial trees. The stack stays **$0**. Paid promo / SaaS tools such as Sollo, Skool, and paid dubbing services are forbidden.

Licenses below were checked against upstream LICENSE files and project docs in December 2026. Re-read the upstream license before shipping a derivative.

## Active engines to prefer

| Engine | Role in this suite | License notes |
| --- | --- | --- |
| [Remotion](https://github.com/remotion-dev/remotion) | Optional React timeline renderer | **Not OSI MIT.** Free License covers individuals and organizations with **up to 3 people** (founders and contractors count toward headcount as of Remotion 5.0). Headcount of 4+ needs a Company License. Do not treat Remotion as unrestricted MIT. |
| [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | Reference short-video pipeline | MIT. Active. Use as a product; do not assume its stock/TTS defaults are copyright-safe. |
| [VideoLingo](https://github.com/Huanshere/VideoLingo) | Reference caption / translation pipeline | Apache-2.0. |
| [NarratoAI](https://github.com/linyqh/NarratoAI) | Reference narration-first editing | MIT. |
| [MoviePy](https://github.com/Zulko/moviepy) | Optional Python edit graph | MIT. |
| [WhisperX](https://github.com/m-bain/whisperX) | Word-level alignment alternative | BSD-2-Clause. |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | Default ASR / word timestamps | MIT. |
| [pysubs2](https://github.com/tkarabela/pysubs2) | ASS/SRT read-write | MIT. |
| [Manim Community](https://github.com/ManimCommunity/manim) | Math / explainer animation | MIT (3Blue1Brown LLC + Manim Community Developers). |
| [Playwright](https://github.com/microsoft/playwright) | Headless Chromium capture for HTML/SVG/GSAP/Canvas scenes via `scripts/render_html_scene.py` | Apache-2.0. Respect site terms; screenshots still need a copyright review. |
| [GSAP](https://gsap.com/) | Optional HTML scene animation library | Free no-charge license as of 2025, including commercial use. Not OSI open source. Do not vendor-strip its notices. Prefer a local copy inside the scene folder; never put keys in HTML. |
| [Matplotlib](https://matplotlib.org/) | Charts and stat cards | Matplotlib license (PSF-based, BSD-compatible). |
| [edge-tts](https://github.com/rany2/edge-tts) | Online neural TTS | LGPL-3.0 (one file MIT). Fine as a **tool dependency**; do not vendor-copy LGPL sources into `scripts/`. Voices remain subject to the service terms. |
| [kokoro](https://github.com/hexgrad/kokoro) / kokoro-tts | Local TTS fallback | Apache-2.0 weights and library. |

Also used at runtime: FFmpeg/ffprobe (LGPL/GPL depending on build), Pillow (HPND), RapidOCR (Apache-2.0).

## Avoid for new work

| Project | Why |
| --- | --- |
| [stable-ts](https://github.com/jianfch/stable-ts) | **Archived.** Do not start new alignment work here. Use faster-whisper or WhisperX. |
| MoneyPrinterPlus | Stale (no meaningful maintenance since 2025). GPL-3.0. Do not copy into this MIT-oriented `scripts/` tree. |
| ShortGPT | Stale (last substantive commits in 2025). Treat as unmaintained. |
| editly | Stale (last pushes in 2025). Prefer FFmpeg + the CLIs in this repo. |
| Any **CC BY-NC-SA** repository | Non-commercial / share-alike terms are incompatible with copying code into this suite. |
| Repositories with **no LICENSE** | All rights reserved by default. Do not copy code. |
| Paid dubbing / promo SaaS (including Sollo, Skool, paid dubbing tools) | This suite is $0 only. Use YouTube Auto-Dubbing, `edge-tts`, `kokoro-tts`, and `scripts/mix_dub.py`. |

## v2.6 specialist upstreams (reference only)

These free public skills informed the specialist modules. Distill techniques. Do not vendor their trees into `scripts/`.

| Upstream | Used by |
| --- | --- |
| [free_stick_man_video_skill](https://github.com/i-amraj/free_stick_man_video_skill) | stickman-and-2d-explainer |
| [explainer-director](https://github.com/mdhassan91/explainer-director) | stickman-and-2d-explainer |
| [html-explainer-video](https://github.com/lucasnotfound59/html-explainer-video) | stickman-and-2d-explainer |
| [vibe-knowledge-video](https://github.com/xiazhuo123456789/vibe-knowledge-video) | knowledge-motion-and-paper-thumb |
| [ctrl-h](https://github.com/heshamadel1/ctrl-h) | knowledge-motion-and-paper-thumb |
| [motion-film](https://github.com/Praduan-1510/motion-film) | knowledge-motion-and-paper-thumb |
| [video-director](https://github.com/aakashH242/video-director) | knowledge-motion-and-paper-thumb |
| [director-skills](https://github.com/jiazehe0818/director-skills) | knowledge-motion-and-paper-thumb |
| [humanizer-zh-next](https://github.com/Hyacehila/humanizer-zh-next) | humanize-writing-zh-en |
| [humanize](https://github.com/nudarofficial/humanize) | humanize-writing-zh-en |
| [motion-preflight-qa](https://github.com/Shk2005/motion-preflight-qa) | shorts-safe-zone-and-export-qa |
| [reel-studio-skill](https://github.com/tofuurem/reel-studio-skill) | shorts-safe-zone-and-export-qa |
| [Roshi-Skills](https://github.com/ShadowByteEG/Roshi-Skills) | turnkey-channel-pipelines |
| [youtube-long-video-automation](https://github.com/asjadfar/youtube-long-video-automation) | turnkey-channel-pipelines |
| [youtube-shorts-automation](https://github.com/asjadfar/youtube-shorts-automation) | turnkey-channel-pipelines |
| [reddit-shorts-automation](https://github.com/NewGamer62/reddit-shorts-automation) | turnkey-channel-pipelines |
| [TinyParadoxTV](https://github.com/Ballistic99/TinyParadoxTV) | turnkey-channel-pipelines |
| [faceless-creator-kit-free](https://github.com/afraimhossainruman/faceless-creator-kit-free) | turnkey-channel-pipelines |

## v2.7 specialist upstreams (reference only)

These free specialist skills informed the v2.7 modules. Distill techniques. Do not vendor their trees, license wrappers, or key-handling steps into this repository.

| Slug | Used by |
| --- | --- |
| muse-youtube-shorts-faceless-channel-operating-system | shorts-hooks-and-muse-os |
| 3-second-hook-check-free-9-16-shorts-hook-qa | shorts-hooks-and-muse-os |
| youtube-documentary-video-maker-from-one-prompt | documentary-and-whatif-explainer |
| what-if-explainer-shorts | documentary-and-whatif-explainer |
| youtube-creator-intelligence-scripts-hooks-analytics | documentary-and-whatif-explainer |
| video-fast | chinese-audio-first-narration |
| anime-content-automation-skills | chinese-audio-first-narration |
| ai-video-animator-stickman-director | stickman-and-2d-explainer |
| stickman-outlier-video-pipeline-turn-viral-shorts-patterns | stickman-and-2d-explainer |

## Copying rules for this repository

1. `scripts/*.py` stay original, clean, and MIT-compatible.
2. Installing a library as a dependency is not the same as pasting its source.
3. LGPL tools (edge-tts, many FFmpeg builds) may be invoked as external programs; do not relicense their code as MIT.
4. Remotion’s 3-person free commercial threshold is a product license, not an open-source grant.
5. Stock footage, fonts, models, and TTS voices keep their own terms even when the engine license is permissive.
