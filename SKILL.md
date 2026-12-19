# Master Orchestrator Skill (v2.3)

Single entry point for every YouTube production. Route **every** video — long-form and Shorts — strictly through the six production stages, and apply Module 07 whenever craft would move beyond the starter template:

1. [`skills/01-script-and-pacing/SKILL.md`](./skills/01-script-and-pacing/SKILL.md)
2. [`skills/02-voice-and-audio/SKILL.md`](./skills/02-voice-and-audio/SKILL.md)
3. [`skills/03-visual-and-editing/SKILL.md`](./skills/03-visual-and-editing/SKILL.md)
4. [`skills/04-subtitles-and-alignment/SKILL.md`](./skills/04-subtitles-and-alignment/SKILL.md)
5. [`skills/05-qa-and-copyright/SKILL.md`](./skills/05-qa-and-copyright/SKILL.md)
6. [`skills/06-packaging-and-upload/SKILL.md`](./skills/06-packaging-and-upload/SKILL.md)
7. [`skills/07-creative-evolution/SKILL.md`](./skills/07-creative-evolution/SKILL.md) — guarded creative evolution (cross-cutting)

Do not skip a production stage. Do not invent a parallel workflow. Module 07 never replaces stages `01`–`06`.

## Iron Rule (No Regression)

Always `git pull` the latest `main` of this repository **before starting any video**.

Never revert to legacy workflows, ad-hoc hardcoded timings, or unverified scripts.

This rule applies to **both Long-Form and Shorts**.

```bash
git pull --ff-only origin main
```

Read this file, then execute stages `01` → `06` in order. Consult Module 07 before any creative experiment. Cross-check [`mistakes.md`](./mistakes.md), [`best-practices.md`](./best-practices.md), and [`qa-checklist.md`](./qa-checklist.md) before delivery.

## Two-Layer Creative Rule

- **Layer 1 — Immutable Quality Floor:** Skills `02`–`05` and `scripts/full_video_qa.py` stay locked. Zero Content ID claims, zero background jitter/flicker, single-line synced primary-language hard-subs, dual `zh-Hant` + `en` YouTube CC tracks, zero unintentional repeated footage, preview-vs-full visual style lock, and the Private-upload QA gate. No experiment may violate Layer 1.
- **Layer 2 — Guarded Creative Evolution:** Agents may study high-performing videos in the same niche and adopt a better hook, structure, hybrid technique, or graphic **only** when the change raises viewer quality and passes all four Module 07 guardrails: evidence-based inspiration, one variable per experiment, a mandatory 30-second preview on the full-video pipeline, and a 48–72h CTR/AVD promote-or-rollback decision.

## Three Pacing Tiers by Channel Type

Pacing is **not** one-size-fits-all. Choose the tier from the channel type and lock it in `script.json` as `channel_tier`.

| Tier | Channel type | Typical length | Visual cadence | Defaults |
| --- | --- | --- | --- | --- |
| **A — Slow / Sleep & Ambient** | Sleep, ambient, long calm narration | 2–3h+ continuous | Low-brightness calm visuals; slow subtle motion or crossfades every tens of seconds / at chapter boundaries | **No** 2–3s rapid cuts. **No** distracting burned-in subtitles by default. |
| **B — Medium / Business, Finance & Educational Explainer** | Explainers, finance, education | 8–20 min | Meaningful visual progression every **4–8 seconds** | Timelines, charts, brand/data comparisons, official/news screenshots, key callouts. Clarity and logic first. |
| **C — Fast / Commentary, Recaps & All Shorts** | Commentary, recaps, **every Short** | Shorts ≤ 60s; recaps vary | Visual change every **2–4 seconds** | Freeze-frames with yellow highlight/zoom callout boxes, short muted clips, side-by-side comparisons, progressive infographics. Shorts single-shot minimum **1.5–2.0 seconds**. |

Shorts always use **Tier C**, even if the parent channel is Tier A or Tier B.

A Module 07 experiment may refine craft inside the locked tier. It may not import Tier C rapid cuts into Tier A, or leave a Tier C Short on a static frame.

## Anti-Flicker & Anti-Jitter Standard

- Prefer a `static` / `hold` clip over jittery motion.
- Never run raw-resolution FFmpeg `zoompan` or integer `crop()` for slow pan/zoom. Use `scripts/render_visuals.py`: 6x–8x supersampled `zoompan` (default 8x) or Pillow float-box `LANCZOS` resize.
- Burn subtitles **after** motion so text stays rock-steady.
- Shorts single-shot minimum duration is **1.5–2.0 seconds**. Avoid 0.4–0.8s micro-cuts and sudden framing/zoom jumps on the same image.
- Full-length QA fails on background jitter or brightness flicker. See Skill 05.

## Mandatory pipeline

### 01 — Script and pacing
Write a standalone script. Shorts are never lazily clipped from a long video. Emit canonical `script.json` with `channel_tier`, `aspect_ratio`, `language`, and `segments[]`. If the hook or structure is an experiment, open a Module 07 log first.

### 02 — Voice and audio
Generate expressive narrative voiceover (`edge-tts` or `kokoro-tts`). Mix with strictly copyright-free BGM via [`scripts/mix_audio.py`](./scripts/mix_audio.py). Target **−14 to −18 LUFS**. Auto-duck BGM under narration. Mute original clip audio by default.

### 03 — Visuals and editing
Build the hybrid visual stack with the **90/10 rule** and a strict **Visual Style Lock**. Render with [`scripts/render_visuals.py`](./scripts/render_visuals.py). Any 30-second test clip must use the exact same pipeline and visual style as the full video. Follow the Anti-Flicker & Anti-Jitter Standard. A new visual style, effect, transition, or format must pass the Module 07 30-second preview gate before a full-length render.

### 04 — Subtitles and alignment
Align words with `faster-whisper` (or WhisperX) and write single-line ASS via [`scripts/align_and_burn_subs.py`](./scripts/align_and_burn_subs.py). Use `WrapStyle: 0`. Never use `WrapStyle: 2`. For Tier B and Tier C, including all Shorts, hard-burn the channel **primary language** after picture motion is locked: Traditional Chinese `zh-Hant` on Chinese channels, English `en` on English channels. Tier A skips burned-in subtitles by default.

Every long-form video and every Short with speech must also keep two timestamp-synced CC files: `<slug>.zh-Hant.srt` and `<slug>.en.srt`. Export the primary track with `--srt`, translate cue-for-cue without changing timestamps, and keep exact 1:1 cue counts. See Skill 04.

### 05 — QA and copyright
Run [`scripts/full_video_qa.py`](./scripts/full_video_qa.py) from `0:00` to the end, including the default jitter/flicker gate and the bilingual SRT flags `--zh-srt` / `--en-srt`. Then upload **Private** to YouTube Studio and confirm zero Content ID claims / zero copyright restrictions before publishing.

### 06 — Packaging and upload
Apply thumbnail, title, description, chapters, region/language defaults, cadence, and the safety valve in the packaging skill. In YouTube Studio → Subtitles (字幕), upload **both** Chinese (Traditional) and English `.srt` tracks for long-form videos and Shorts before publishing.

### 07 — Creative evolution
Consult Module 07 before any hook, structure, visual, effect, or format experiment. After an approved experiment is published, wait 48–72 hours, compare CTR and AVD/retention to the channel baseline, then promote a clear win into the playbook or roll back to the proven baseline. See Module 07 for the experiment log.

## Runnable CLI

```bash
pip install -r scripts/requirements.txt

python3 scripts/mix_audio.py --narration narration.wav --bgm bgm.wav --out mix.wav --lufs -16
python3 scripts/render_visuals.py kenburns --image still.jpg --out kb.mp4 --duration 4 --aspect 16:9
python3 scripts/render_visuals.py static --image still.jpg --out hold.mp4 --duration 2 --aspect 16:9
python3 scripts/align_and_burn_subs.py --from-cues cues.json --video silent.mp4 --ass subs.ass --srt my-video.en.srt --out burned.mp4 --language en
python3 scripts/check_bilingual_srt.py --zh-srt my-video.zh-Hant.srt --en-srt my-video.en.srt
python3 scripts/full_video_qa.py --video final.mp4 --out qa-out --language en --zh-srt my-video.zh-Hant.srt --en-srt my-video.en.srt
```

## Delivery floor

- Latest `main` pulled; no legacy workflow.
- Correct pacing tier for the channel type.
- Zero-jitter motion or a static hold; primary-language subtitles burned after motion.
- Dual `zh-Hant` + `en` `.srt` tracks with 1:1 cue timing; both uploaded in YouTube Studio.
- Copyright-safe picture and music; original clip audio muted by default.
- Preview and full video share one rendering pipeline.
- Full-length QA passed, including jitter/flicker and bilingual SRT; Private upload shows zero Content ID claims.
- Any creative experiment passed Module 07: one variable, approved 30-second preview, Layer 1 intact.
- No personal names, emails, channel handles, or machine-local paths written into this repository.
