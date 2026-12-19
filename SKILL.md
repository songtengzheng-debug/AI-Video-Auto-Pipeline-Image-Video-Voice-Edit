# Master Orchestrator Skill (v2.1)

Single entry point for every YouTube production. Route **every** video — long-form and Shorts — strictly through the six modular sub-skills:

1. [`skills/01-script-and-pacing/SKILL.md`](./skills/01-script-and-pacing/SKILL.md)
2. [`skills/02-voice-and-audio/SKILL.md`](./skills/02-voice-and-audio/SKILL.md)
3. [`skills/03-visual-and-editing/SKILL.md`](./skills/03-visual-and-editing/SKILL.md)
4. [`skills/04-subtitles-and-alignment/SKILL.md`](./skills/04-subtitles-and-alignment/SKILL.md)
5. [`skills/05-qa-and-copyright/SKILL.md`](./skills/05-qa-and-copyright/SKILL.md)
6. [`skills/06-packaging-and-upload/SKILL.md`](./skills/06-packaging-and-upload/SKILL.md)

Do not skip a stage. Do not invent a parallel workflow.

## Iron Rule (No Regression)

Always `git pull` the latest `main` of this repository **before starting any video**.

Never revert to legacy workflows, ad-hoc hardcoded timings, or unverified scripts.

This rule applies to **both Long-Form and Shorts**.

```bash
git pull --ff-only origin main
```

Read this file, then execute stages `01` → `06` in order. Cross-check [`mistakes.md`](./mistakes.md), [`best-practices.md`](./best-practices.md), and [`qa-checklist.md`](./qa-checklist.md) before delivery.

## Three Pacing Tiers by Channel Type

Pacing is **not** one-size-fits-all. Choose the tier from the channel type and lock it in `script.json` as `channel_tier`.

| Tier | Channel type | Typical length | Visual cadence | Defaults |
| --- | --- | --- | --- | --- |
| **A — Slow / Sleep & Ambient** | Sleep, ambient, long calm narration | 2–3h+ continuous | Low-brightness calm visuals; slow subtle motion or crossfades every tens of seconds / at chapter boundaries | **No** 2–3s rapid cuts. **No** distracting burned-in subtitles by default. |
| **B — Medium / Business, Finance & Educational Explainer** | Explainers, finance, education | 8–20 min | Meaningful visual progression every **4–8 seconds** | Timelines, charts, brand/data comparisons, official/news screenshots, key callouts. Clarity and logic first. |
| **C — Fast / Commentary, Recaps & All Shorts** | Commentary, recaps, **every Short** | Shorts ≤ 60s; recaps vary | Visual change every **2–4 seconds** | Freeze-frames with yellow highlight/zoom callout boxes, short muted clips, side-by-side comparisons, progressive infographics. Shorts single-shot minimum **1.5–2.0 seconds**. |

Shorts always use **Tier C**, even if the parent channel is Tier A or Tier B.

## Anti-Flicker & Anti-Jitter Standard

- Prefer a `static` / `hold` clip over jittery motion.
- Never run raw-resolution FFmpeg `zoompan` or integer `crop()` for slow pan/zoom. Use `scripts/render_visuals.py`: 6x–8x supersampled `zoompan` (default 8x) or Pillow float-box `LANCZOS` resize.
- Burn subtitles **after** motion so text stays rock-steady.
- Shorts single-shot minimum duration is **1.5–2.0 seconds**. Avoid 0.4–0.8s micro-cuts and sudden framing/zoom jumps on the same image.
- Full-length QA fails on background jitter or brightness flicker. See Skill 05.

## Mandatory pipeline

### 01 — Script and pacing
Write a standalone script. Shorts are never lazily clipped from a long video. Emit canonical `script.json` with `channel_tier`, `aspect_ratio`, `language`, and `segments[]`.

### 02 — Voice and audio
Generate expressive narrative voiceover (`edge-tts` or `kokoro-tts`). Mix with strictly copyright-free BGM via [`scripts/mix_audio.py`](./scripts/mix_audio.py). Target **−14 to −18 LUFS**. Auto-duck BGM under narration. Mute original clip audio by default.

### 03 — Visuals and editing
Build the hybrid visual stack with the **90/10 rule** and a strict **Visual Style Lock**. Render with [`scripts/render_visuals.py`](./scripts/render_visuals.py). Any 30-second test clip must use the exact same pipeline and visual style as the full video. Follow the Anti-Flicker & Anti-Jitter Standard.

### 04 — Subtitles and alignment
For Tier B and Tier C, align words with `faster-whisper` (or WhisperX) and burn single-line ASS via [`scripts/align_and_burn_subs.py`](./scripts/align_and_burn_subs.py). Use `WrapStyle: 0`. Never use `WrapStyle: 2`. Burn after picture motion is locked. Tier A skips burned-in subtitles by default.

### 05 — QA and copyright
Run [`scripts/full_video_qa.py`](./scripts/full_video_qa.py) from `0:00` to the end, including the default jitter/flicker gate. Then upload **Private** to YouTube Studio and confirm zero Content ID claims / zero copyright restrictions before publishing.

### 06 — Packaging and upload
Apply thumbnail, title, description, chapters, region/language defaults, cadence, and the safety valve in the packaging skill.

## Runnable CLI

```bash
pip install -r scripts/requirements.txt

python3 scripts/mix_audio.py --narration narration.wav --bgm bgm.wav --out mix.wav --lufs -16
python3 scripts/render_visuals.py kenburns --image still.jpg --out kb.mp4 --duration 4 --aspect 16:9
python3 scripts/render_visuals.py static --image still.jpg --out hold.mp4 --duration 2 --aspect 16:9
python3 scripts/align_and_burn_subs.py --from-cues cues.json --video silent.mp4 --ass subs.ass --out burned.mp4
python3 scripts/full_video_qa.py --video final.mp4 --out qa-out --language en
```

## Delivery floor

- Latest `main` pulled; no legacy workflow.
- Correct pacing tier for the channel type.
- Zero-jitter motion or a static hold; subtitles burned after motion.
- Copyright-safe picture and music; original clip audio muted by default.
- Preview and full video share one rendering pipeline.
- Full-length QA passed, including jitter/flicker; Private upload shows zero Content ID claims.
- No personal names, emails, channel handles, or machine-local paths written into this repository.
