# YouTube Production Skill Suite (v2.1)

Modular, executable production system for long-form videos and Shorts.

> Last updated: 2026-12-19 (v2.1)

## Iron Rule (No Regression)

Always `git pull` the latest `main` **before starting any video**. Never revert to legacy workflows, ad-hoc hardcoded timings, or unverified scripts. This applies to **both Long-Form and Shorts**.

```bash
git pull --ff-only origin main
```

Then start at [`SKILL.md`](./SKILL.md). That master orchestrator routes every production through `skills/01-*` → `skills/06-*`.

## What changed in v2.1

- Zero-jitter Ken Burns: default 8x lanczos-supersampled `zoompan`, then lanczos downscale. Optional `--engine pillow` uses float-box `LANCZOS` resize. Raw-resolution `zoompan` and integer `crop()` are forbidden for slow pan/zoom.
- `static` / `hold` mode for rock-steady still clips when stillness beats motion.
- Automated background jitter and brightness-flicker QA in `scripts/full_video_qa.py`.
- Anti-Flicker & Anti-Jitter Standard: burn subtitles after motion, keep Shorts shots at least 1.5–2.0 seconds, prefer a static hold over jittery motion.

## What changed in v2.0

- Master orchestrator plus six modular sub-skills.
- Three pacing tiers by channel type (sleep/ambient, explainer, commentary/Shorts). The old one-size-fits-all “change every 2–3 seconds” rule is retired.
- Four tested CLI scripts under `scripts/` for mix, visuals, subtitles, and full-length QA.
- Single-line ASS burn-in with `WrapStyle: 0` (never `WrapStyle: 2`).
- Mandatory Private YouTube Studio upload with zero Content ID claims before publishing.

## File map

| Path | Role |
| --- | --- |
| [`SKILL.md`](./SKILL.md) | Master orchestrator and iron rule |
| [`skills/01-script-and-pacing/SKILL.md`](./skills/01-script-and-pacing/SKILL.md) | Script schema, hook, pacing tiers |
| [`skills/02-voice-and-audio/SKILL.md`](./skills/02-voice-and-audio/SKILL.md) | Voiceover, BGM, loudness, ducking |
| [`skills/03-visual-and-editing/SKILL.md`](./skills/03-visual-and-editing/SKILL.md) | Hybrid visuals, 90/10 rule, style lock, anti-jitter motion |
| [`skills/04-subtitles-and-alignment/SKILL.md`](./skills/04-subtitles-and-alignment/SKILL.md) | Word alignment and ASS burn-in |
| [`skills/05-qa-and-copyright/SKILL.md`](./skills/05-qa-and-copyright/SKILL.md) | Full-length QA, jitter/flicker gate, Content ID |
| [`skills/06-packaging-and-upload/SKILL.md`](./skills/06-packaging-and-upload/SKILL.md) | Thumbnail, metadata, cadence |
| [`scripts/`](./scripts/) | Runnable Python CLIs |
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
```

FFmpeg and ffprobe must be on `PATH`.

## Privacy

This is a public repository. Keep every file generic: no real person names, emails, channel handles or URLs, account nicknames, or local machine paths.
