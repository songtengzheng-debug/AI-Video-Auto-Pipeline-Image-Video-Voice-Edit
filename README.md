# YouTube Production Skill Suite (v2.5)

Modular, executable production system for long-form videos and Shorts.

> Last updated: 2026-12-19 (v2.5)

## Iron Rule (No Regression)

Always `git pull` the latest `main` **at the start of every scheduled run and before starting any video**. Never revert to legacy workflows, ad-hoc hardcoded timings, or unverified scripts. This applies to **both Long-Form and Shorts**.

```bash
git pull --ff-only origin main
```

Then start at [`SKILL.md`](./SKILL.md). That master orchestrator routes every production through `skills/01-*` → `skills/06-*`, through [`skills/07-creative-evolution/SKILL.md`](./skills/07-creative-evolution/SKILL.md) whenever craft would move beyond the starter template, and through [`skills/08-personal-ip-and-anti-template/SKILL.md`](./skills/08-personal-ip-and-anti-template/SKILL.md) on every video.

The suite is **1 Master Skill + 8 Modular Sub-Skills + 5 CLI Scripts + 1 [`templates/IP_BIBLE.template.md`](./templates/IP_BIBLE.template.md)**. Each agent runs end-to-end as its own QA gatekeeper and publisher. Each channel instantiates the IP Bible once in its own local workspace.

## What changed in v2.5

- Added Module 08: Personal IP Bible, Modular Anti-Template Rotation, and YouTube Monetization Guardrails.
- Core architecture: **20% Fixed IP Core + 80% Modular Lego Rotation**. The fingerprint (persona, stance, palette, thumbnail signature, sonic signature, proprietary segment, comment loop) stays locked. Four narrative blueprints (`A/B/C/D`) rotate so consecutive videos never share the same blueprint, hook type, or opening visual rhythm.
- Four hard monetization guardrails against Generic / Repetitive / Template-Mass-Produced Content: Pre-Script 3 Non-Generic Seeds, Script Line-Out Test (劃線測試 ≥ 30% uniqueness), Top-20 competitor title differentiation, and the YouTube Studio Altered / Synthetic content disclosure check.
- New copy-ready [`templates/IP_BIBLE.template.md`](./templates/IP_BIBLE.template.md). Each channel fills a local `IP_BIBLE.md` and keeps the per-video blueprint ledger there. Filled bibles stay out of this public repository.
- Skill 01 now blocks voice generation until the seeds, line-out test, and blueprint rotation pass. Skill 06 and `qa-checklist.md` now require Top-20 title differentiation, blueprint logging, and the disclosure check.

## What changed in v2.4

- Autonomous Self-QA & Self-Publish Mode: every video-production agent runs 100% independently from script through Public publish.
- Upload to YouTube Studio as **Unlisted** or **Private** first. Never publish a raw file before checks finish.
- Four mandatory hard gates before Public: `scripts/full_video_qa.py` PASS, `scripts/check_bilingual_srt.py` PASS, YouTube Studio Checks (Copyright) at 0 issues / no Content ID claims, and both Chinese (Traditional `zh-Hant`) and English (`en`) `.srt` tracks uploaded.
- If any gate fails: do not publish; diagnose the exact failure and timestamp, fix the root cause, re-render or re-upload, and re-run QA until all 4 gates pass.
- Once all 4 gates PASS, the agent immediately switches visibility to **Public** with no wait for human or external manager approval.
- After Public, post a one-line chat confirmation with the public YouTube URL, video type (Long / Short), and `QA PASS (Copyright 0, ZH+EN CC)`.
- Each agent keeps its own recurring schedule (cadence per channel tier), pulls this repo at the start of every scheduled run, and tracks 48–72h CTR and retention.
- Autonomous safety valve: if 2 consecutive long videos underperform, pause long-video uploads for 1 day or slow to recovery cadence, run a Module 07 audit on thumbnails/titles/hooks, fix packaging, then resume.

## What changed in v2.3

- Bilingual Chinese + English subtitle standard for every channel, long-form video, and Short.
- Hard-burn only the channel primary language: Traditional Chinese `zh-Hant` on Chinese channels, English `en` on English channels. Existing single-line hard-sub rules stay in force. Tier A still skips burned-in subtitles by default.
- Every video with speech keeps two timestamp-synced CC files: `<slug>.zh-Hant.srt` and `<slug>.en.srt`, with exact 1:1 cue counts, matching timestamps, and natural idiomatic translation.
- `scripts/align_and_burn_subs.py --srt` exports the aligned primary-language SubRip file alongside ASS burn-in.
- Zero-extra-dependency bilingual SRT QA in `scripts/check_bilingual_srt.py`, also invoked by `scripts/full_video_qa.py --zh-srt` / `--en-srt` or `--bilingual-srt`.
- YouTube Studio → Subtitles (字幕) must receive **both** Chinese (Traditional) and English tracks before publishing long-form videos or Shorts. Dual CC keeps the primary language on screen, lets viewers toggle the secondary language, improves bilingual search indexing, and prepares 1:1 files for future Multi-Language Audio (多音軌).

## What changed in v2.2

- Added Module 07: Creative Evolution & Safe Experimentation, with a Two-Layer Architecture.
- Layer 1 locks the quality floor in skills `02`–`05` and `scripts/full_video_qa.py`: zero Content ID claims, zero jitter/flicker, single-line synced subtitles, zero unintentional repeated footage, preview-vs-full style lock, and the Private-upload QA gate.
- Layer 2 lets producers study high-performing niche patterns and adopt improvements only when they raise viewer quality and pass four guardrails: evidence-based inspiration, a single-variable experiment, a mandatory 30-second preview on the full-video pipeline, and a 48–72h CTR/AVD promote-or-rollback decision.
- Experiment log template plus good/bad examples for Tier A, Tier B, and Tier C.

## What changed in v2.1

- Zero-jitter Ken Burns: default 8x lanczos-supersampled `zoompan`, then lanczos downscale. Optional `--engine pillow` uses float-box `LANCZOS` resize. Raw-resolution `zoompan` and integer `crop()` are forbidden for slow pan/zoom.
- `static` / `hold` mode for rock-steady still clips when stillness beats motion.
- Automated background jitter and brightness-flicker QA in `scripts/full_video_qa.py`.
- Anti-Flicker & Anti-Jitter Standard: burn subtitles after motion, keep Shorts shots at least 1.5–2.0 seconds, prefer a static hold over jittery motion.

## What changed in v2.0

- Master orchestrator plus six modular production sub-skills.
- Three pacing tiers by channel type (sleep/ambient, explainer, commentary/Shorts). The old one-size-fits-all “change every 2–3 seconds” rule is retired.
- Four tested CLI scripts under `scripts/` for mix, visuals, subtitles, and full-length QA.
- Single-line ASS burn-in with `WrapStyle: 0` (never `WrapStyle: 2`).
- Mandatory Private YouTube Studio upload with zero Content ID claims before publishing.

## File map

| Path | Role |
| --- | --- |
| [`SKILL.md`](./SKILL.md) | Master orchestrator, iron rule, self-QA / self-publish gate |
| [`skills/01-script-and-pacing/SKILL.md`](./skills/01-script-and-pacing/SKILL.md) | Script schema, hook, pacing tiers, seeds, line-out test, blueprint rotation |
| [`skills/02-voice-and-audio/SKILL.md`](./skills/02-voice-and-audio/SKILL.md) | Voiceover, BGM, loudness, ducking |
| [`skills/03-visual-and-editing/SKILL.md`](./skills/03-visual-and-editing/SKILL.md) | Hybrid visuals, 90/10 rule, style lock, anti-jitter motion |
| [`skills/04-subtitles-and-alignment/SKILL.md`](./skills/04-subtitles-and-alignment/SKILL.md) | Word alignment, primary-language ASS burn-in, dual ZH/EN `.srt` |
| [`skills/05-qa-and-copyright/SKILL.md`](./skills/05-qa-and-copyright/SKILL.md) | Full-length QA, bilingual SRT gate, Unlisted/Private copyright check, four hard gates |
| [`skills/06-packaging-and-upload/SKILL.md`](./skills/06-packaging-and-upload/SKILL.md) | Thumbnail, metadata, dual CC upload, title differentiation, disclosure check, self-publish, cadence, safety valve |
| [`skills/07-creative-evolution/SKILL.md`](./skills/07-creative-evolution/SKILL.md) | Two-layer creative evolution, four guardrails, experiment log, underperformance audit |
| [`skills/08-personal-ip-and-anti-template/SKILL.md`](./skills/08-personal-ip-and-anti-template/SKILL.md) | Personal IP fingerprint, A/B/C/D rotation, four monetization guardrails |
| [`templates/IP_BIBLE.template.md`](./templates/IP_BIBLE.template.md) | Copy-ready channel IP Bible and local production ledger |
| [`scripts/`](./scripts/) | Runnable Python CLIs (`mix_audio`, `render_visuals`, `align_and_burn_subs`, `full_video_qa`, `check_bilingual_srt`) |
| [`docs/verified-open-source-engines.md`](./docs/verified-open-source-engines.md) | 2026 engine and license reference |
| [`mistakes.md`](./mistakes.md) | Failure modes that must not recur |
| [`best-practices.md`](./best-practices.md) | Current production standards |
| [`qa-checklist.md`](./qa-checklist.md) | Hard delivery gate |

## Quick start

```bash
pip install -r scripts/requirements.txt
python3 scripts/mix_audio.py --help
python3 scripts/render_visuals.py --help
python3 scripts/align_and_burn_subs.py --help
python3 scripts/full_video_qa.py --help
python3 scripts/check_bilingual_srt.py --help
```

FFmpeg and ffprobe must be on `PATH`.

Copy [`templates/IP_BIBLE.template.md`](./templates/IP_BIBLE.template.md) into the channel workspace as `IP_BIBLE.md` before the next script.

## Privacy

This is a public repository. Keep every file generic: no real person names, emails, channel handles or URLs, account nicknames, or local machine paths.
