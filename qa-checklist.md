# Delivery and publish checklist (v2.3)

Every long-form video and every Short must pass every item before review or publish. One miss blocks delivery.

## Start

- [ ] Latest `main` pulled (`git pull --ff-only origin main`) and `SKILL.md` plus `skills/01-*` → `skills/06-*` followed. Module 07 applied if craft departed from the starter template.
- [ ] No legacy workflow, hardcoded timings, or unverified scripts.
- [ ] `script.json` records `channel_tier`, `aspect_ratio`, `language`, and `segments[]`.
- [ ] Pacing matches the tier: **A** slow/ambient, **B** 4–8s, **C** 2–4s. Shorts use Tier C and a standalone script.
- [ ] Shorts single-shot duration is at least **1.5–2.0 seconds**. No 0.4–0.8s micro-cuts.

## Audio

- [ ] Narrative voiceover has natural emotion; not a flat read.
- [ ] Mix produced with `scripts/mix_audio.py` (ducking + two-pass loudnorm).
- [ ] Integrated loudness is between **−14 and −18 LUFS**.
- [ ] BGM is copyright-free. No original movie/trailer music.
- [ ] Original clip audio muted, except at most 1–2 punchline/meme moments of 2–3 seconds.
- [ ] Narration tails keep ≥ 0.3s; last line is not cut by `-shortest` or a fade-out.

## Picture

- [ ] Hybrid stack follows the 90/10 rule and the tier cadence.
- [ ] Visuals rendered with the locked pipeline (`scripts/render_visuals.py` or the same equivalent path used for the 30s test).
- [ ] Ken Burns uses 6x–8x supersampled `zoompan` or Pillow float-box `LANCZOS`. No raw-resolution `zoompan` and no integer `crop()` pan/zoom.
- [ ] Static / hold used when stillness beats motion.
- [ ] 30-second test clip and full video share the exact same rendering pipeline and visual style.
- [ ] No unintentional repeated clips. No official trailer loops. Copyrighted motion inserts stay 1–3 seconds.
- [ ] Callouts and source labels do not cover narration subtitles or chart numbers.
- [ ] No sudden framing or zoom jumps on the same still.

## Subtitles

- [ ] Tier A: burned-in subtitles skipped by default (`--skip-subtitles` on QA). Dual `.srt` tracks are still required when speech is present.
- [ ] Tier B/C and all Shorts: hard-burn the channel primary language only (`zh-Hant` on Chinese channels, `en` on English channels).
- [ ] Tier B/C: single-line ASS from `scripts/align_and_burn_subs.py`, `WrapStyle: 0`, never `WrapStyle: 2`.
- [ ] Subtitles burned **after** motion so text stays rock-steady.
- [ ] CJK ≤ 16 characters per line; Latin ≤ 42 (or equivalent width). No stacked bursts. No dual-language stacked hard-subs.
- [ ] Hard-burn via FFmpeg `ass=`. Bottom-center safe margins. Exact audio alignment. Zero missing lines.
- [ ] Primary-language `.srt` exported with `scripts/align_and_burn_subs.py --srt`.
- [ ] Both `<slug>.zh-Hant.srt` and `<slug>.en.srt` exist, with natural idiomatic translation, exact 1:1 cue count, matching timestamps, zero empty cues, and zero missing lines.
- [ ] `scripts/check_bilingual_srt.py` or `scripts/full_video_qa.py --zh-srt --en-srt` exited 0.

## QA and copyright

- [ ] `scripts/full_video_qa.py` ran on the finished file from `0:00` to the end and exited 0, including `--zh-srt` and `--en-srt` when speech is present.
- [ ] Jitter/flicker gate ran (default on): jumps/sec ≤ 3.0, detrended amplitude ≤ 0.6 px, non-cut luminance jump ≤ 3.0. Scene-cut MAD threshold 8.0.
- [ ] `report.json` / `report.md` include jitter, flicker, and bilingual SRT metrics.
- [ ] Start / mid / end proof frames inspected.
- [ ] Any review fix was applied to the full timeline, then QA was re-run.
- [ ] Video uploaded **Private** to YouTube Studio; copyright checks show **zero Content ID claims** and **zero copyright restrictions**.

## Packaging

- [ ] Thumbnail, title, description, and chapters follow `skills/06-packaging-and-upload/SKILL.md`.
- [ ] Channel region and upload language defaults set (English channels: United States + English (United States); Chinese channels: Traditional Chinese).
- [ ] YouTube Studio → Subtitles (字幕): uploaded **both** Chinese (Traditional) `zh-Hant`/`zh-TW` and English `en` `.srt` tracks before publishing, for long-form and Shorts.
- [ ] Cadence safety valve respected: unresolved QA, bilingual SRT failure, missing CC track, or Content ID means no public publish.
- [ ] Preview and publish links shared when ready.

## Creative experiment (only if Module 07 was used)

- [ ] Layer 1 held: skills `02`–`05` and `scripts/full_video_qa.py` unchanged in outcome (Content ID, jitter/flicker, single-line primary-language sync, dual ZH/EN CC tracks, no repeated footage, style lock, Private QA).
- [ ] Inspiration cites a same-niche high-performing pattern and a 2-line rationale. No invented gimmick.
- [ ] Exactly one new creative element versus the channel baseline.
- [ ] New visual style, effect, transition, or format passed a 30-second preview on the exact full-video pipeline.
- [ ] Experiment log started (hypothesis, source pattern, single change, 30s preview result). 48–72h CTR/AVD promote-or-rollback is scheduled after publish.
