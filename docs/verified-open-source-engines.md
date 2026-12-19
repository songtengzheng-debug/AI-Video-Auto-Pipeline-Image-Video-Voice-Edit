# Verified open-source engines (2026)

Engineering reference for the v2.0 skill suite. Prefer actively maintained projects with a clear license. This repository’s `scripts/` are original code; do not paste from unlicensed or non-commercial trees.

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
| [Playwright](https://github.com/microsoft/playwright) | Screenshot official pages / HTML cards | Apache-2.0. Respect site terms; screenshots still need a copyright review. |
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

## Copying rules for this repository

1. `scripts/*.py` stay original, clean, and MIT-compatible.
2. Installing a library as a dependency is not the same as pasting its source.
3. LGPL tools (edge-tts, many FFmpeg builds) may be invoked as external programs; do not relicense their code as MIT.
4. Remotion’s 3-person free commercial threshold is a product license, not an open-source grant.
5. Stock footage, fonts, models, and TTS voices keep their own terms even when the engine license is permissive.
