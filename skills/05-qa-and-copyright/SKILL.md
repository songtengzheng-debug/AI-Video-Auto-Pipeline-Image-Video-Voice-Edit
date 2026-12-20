# 05 — QA and Copyright (v3.1)

Fifth stage. Nothing ships without a full-length automated gate, a bilingual SRT gate, **and** an Unlisted/Private YouTube Studio copyright check. This agent is its own QA gatekeeper. Do not wait for an external manager or supervisor bot.

Module 08 monetization gates (seeds, line-out, blueprint rotation, Top-20 title differentiation, Altered / Synthetic disclosure) sit beside these technical gates. A technically clean generic video still fails v2.5. v3.0 channel-wide YPP checks also sit beside these gates: 30-second promise payoff, story-skeleton uniqueness, scripture authenticity on Tier A sleep / spiritual channels, sensitive-topic fact-check and disclaimer, and the photorealistic AI reenactment disclosure decision. See [`../08-personal-ip-and-anti-template/SKILL.md`](../08-personal-ip-and-anti-template/SKILL.md).

This stage is part of the Module 07 Layer 1 quality floor. A creative experiment still needs a full-length `scripts/full_video_qa.py` pass, a passing bilingual `.srt` pair, and a clean Unlisted/Private copyright check. See [`../07-creative-evolution/SKILL.md`](../07-creative-evolution/SKILL.md).

## Full-length automated QA

Inspect the finished file from `0:00` to the end. A 30-second preview is not QA.

Every long-form video and every Short with speech must pass the bilingual SRT flags:

```bash
python3 scripts/full_video_qa.py \
  --video final.mp4 \
  --out qa-out \
  --language en \
  --channel-tier B \
  --zh-srt my-video.zh-Hant.srt \
  --en-srt my-video.en.srt
```

Equivalent pair flag:

```bash
python3 scripts/full_video_qa.py \
  --video final.mp4 \
  --out qa-out \
  --language zh-Hant \
  --channel-tier B \
  --bilingual-srt my-video.zh-Hant.srt my-video.en.srt
```

Standalone bilingual check (no video required). This is hard gate 2 and must return **PASS** on its own:

```bash
python3 scripts/check_bilingual_srt.py \
  --zh-srt my-video.zh-Hant.srt \
  --en-srt my-video.en.srt
```

Tier A sleep/ambient (no burned-in subtitles) still runs bilingual SRT QA when speech is present:

```bash
python3 scripts/full_video_qa.py \
  --video final.mp4 \
  --out qa-out \
  --language en \
  --skip-subtitles \
  --channel-tier A \
  --zh-srt my-video.zh-Hant.srt \
  --en-srt my-video.en.srt
```

Useful flags:

- `--language zh|zh-Hant|en|auto`
- `--skip-subtitles` for Tier A burned-in checks
- `--no-whisper` skip speech alignment
- `--no-ocr` skip RapidOCR
- `--skip-jitter` skip background jitter / brightness flicker (off by default)
- `--jitter-seconds 30` native-fps analysis budget (`0` = full video)
- `--expect-aspect 16:9|9:16|any`
- `--zh-srt` and `--en-srt` bilingual YouTube CC tracks
- `--bilingual-srt ZH_SRT EN_SRT` equivalent pair form
- `--srt-tolerance 0.05` maximum allowed bilingual timestamp drift
- `--channel-tier A|B|C` pacing tier for visual-variety checks (default: auto from duration; `A` is sleep-safe)
- `--skip-visual-variety` skip the v2.8 visual-variety / anti-template check

### Checks

1. `ffprobe` stream / duration / audio / resolution, plus `ebur128` / `loudnorm` loudness (−14 to −18 LUFS window).
2. RapidOCR bottom-band scan for multi-line or stacked subtitle bursts (≥ 2 simultaneous subtitle lines).
3. Whisper chunked speech versus burned-in OCR subtitle desync.
4. Missing subtitle gaps during ongoing speech, and flash subtitles shorter than 0.6 seconds.
5. Non-adjacent repeated clip detection using normalized grayscale + color correlation and dHash, after cropping letterbox and the subtitle bar.
6. Background jitter and brightness flicker, enabled by default:
   - Decode native-fps frames and analyze the upper ~60% of the frame so bottom subtitles are excluded.
   - Exclude scene cuts where adjacent-frame MAD > 8.0. MAD is measured on a lightly blurred grayscale crop so 1 px rounding jitter is not mistaken for a hard cut.
   - Estimate frame-to-frame subpixel translation `(dx, dy)` with FFT phase correlation and parabolic peak refinement.
   - **Critical fail (exit 1)** if any of these fire:
     1. Within-shot frames with `hypot(dx, dy) >= 0.5 px` occur **> 3.0 times per second**. Smooth slow pan stays under ~0.3 px/frame; integer-rounded jitter lands around 10–14 jumps/sec.
     2. Detrended cumulative background position amplitude (peak-to-peak after removing the within-shot linear / moving-average trend) exceeds **0.6 px**.
     3. Non-cut adjacent-frame mean luminance jump exceeds **3.0**.
7. Visual variety / anti-template check, enabled by default:
   - Always writes a reminder into `report.md` / `report.json`.
   - Flags an opening that stays on plain solid-color / low-detail frames for more than 10 seconds.
   - Flags excessive consecutive nearly-identical static frames (tier B: 16s; tier C: 8s).
   - Flags a persistent corner badge or bottom bar that stays locked across most scene cuts.
   - `--channel-tier A` keeps those findings as warnings so intentional sleep / ambient holds do not fail QA. Auto-detect treats videos ≥ 90 minutes as tier A when the flag is omitted.
   - Also spot-check proof frames for fake decorative charts and semantically unrelated stock. The script cannot read narration meaning; the producing agent still fails those by eye.
8. Bilingual SRT gate, required whenever `--zh-srt` / `--en-srt` or `--bilingual-srt` is passed (always pass them for videos with speech):
   - both files exist and parse as valid UTF-8 `.srt`
   - exact 1:1 cue count
   - matching start/end timestamps per cue (tolerance ≤ 0.05s)
   - strictly monotonic cues with positive durations
   - no empty cues and no placeholder text (`TODO`, `TBD`, `[untranslated]`)
   - `zh-Hant.srt` contains CJK characters and `en.srt` contains Latin letters across cues
   - structured PASS/FAIL with the failing cue index and timestamps

Jitter, flicker, visual-variety, and bilingual SRT metrics are written into `report.json` and `report.md`.

The script writes `report.json`, `report.md`, and `proof_*.jpg` into `--out`. Exit code **1** means critical failure. Exit code **0** means pass. Hard gate 1 is **PASS** only when `scripts/full_video_qa.py` exits 0 on the finished file from `0:00` to the end.

Also spot-check the proof frames at start, midpoint, and end. Confirm the last spoken line is intact.

v3.1 picture and stem QA beside the automated gate:

- Confirm `bgm_sfx_only.wav` exists beside the master and contains no narration.
- If the picture used HTML/SVG scenes, confirm they were rendered at 30fps through `scripts/render_html_scene.py` (or the same locked equivalent), with no integer-pixel jitter and no stamped identical template across consecutive scenes.
- Confirm the subtitle rule is unchanged: single primary-language hard-subs only (Tier A skips hard-subs) plus dual `zh-Hant` and `en` CC files.

v3.0 editorial QA beside the automated gate:

- Watch `0:00–0:30` and confirm every claim or hook promised by the title and thumbnail is genuinely addressed and backed by real substance. Fail sensationalized fear-mongering and unsatisfying or off-putting clickbait.
- Confirm the story skeleton is unique against the channel’s last 20 videos.
- On Tier A sleep / spiritual channels, confirm real scripture with exact book/chapter citations and no fabricated stories, “secret proofs”, or false healing / wealth / miracle promises.
- On war, crime/law, finance, or health/psychology topics, confirm 2-source verification, no medical/legal/financial advice, no photorealistic AI avatars impersonating real experts/doctors/lawyers, and no gratuitous gore or sensationalized exploitation of victims on true-crime / mystery / survival videos.
- On documentary, true-crime, historical, or business videos with photorealistic AI reenactments of real events or people, confirm the Altered / Synthetic disclosure decision and logged reason before handoff to Skill 06.

If QA fails, fix the root cause across the whole timeline and re-run. Do not patch only the opening. Jitter failures are repaired by re-rendering with supersampled Ken Burns or a static hold, then burning subtitles again. Bilingual SRT failures are repaired by restoring 1:1 cue timing, then re-running the checker.

## Mandatory Unlisted / Private upload

After local QA passes:

1. Upload the master as **Unlisted** or **Private** in YouTube Studio. Never publish a raw upload before checks finish.
2. Open **Checks (Copyright)**.
3. Confirm **0 issues / no Content ID claims** and **zero copyright restrictions**.
4. Hand the cleared master to Skill 06 for dual CC upload. Keep visibility Unlisted or Private until all 4 hard gates PASS.

Muted official trailers can still trigger visual Content ID. If a claim appears, replace the offending picture or music, re-upload as Unlisted or Private, and repeat the copyright check.

YouTube CC upload of both language tracks happens in Skill 06, before Scheduled or Public. Do not treat a missing secondary `.srt` as optional.

## Four mandatory hard gates

Complete **all 4** on T-1, before any Scheduled or Public switch:

| Gate | Pass condition |
| --- | --- |
| 1 | `scripts/full_video_qa.py` returns **PASS** (0:00–end audio/video/subtitle sync, single-line hard-sub, zero repeated footage, zero jitter/flicker, visual-variety / anti-template check, LUFS compliance). |
| 2 | `scripts/check_bilingual_srt.py` returns **PASS** (1:1 cue count, timestamp alignment, natural `zh-Hant` and `en`). |
| 3 | YouTube Studio **Checks (Copyright)** shows **0 issues / no Content ID claims**. |
| 4 | YouTube Studio **Subtitles (字幕)** has **BOTH** Chinese (Traditional `zh-Hant`) and English (`en`) `.srt` tracks uploaded. |

**If ANY gate fails:** do not publish or schedule. Diagnose the exact failure and timestamp, fix the root cause, re-render or re-upload, and re-run QA until **ALL 4 gates PASS**.

**Once ALL 4 gates PASS on T-1:** Skill 06 sets visibility to **Scheduled (`排程`)** for the channel’s target prime-time slot on the next day (T). Do not wait for human or external manager approval. Immediate **Public** is only for catching up a same-day slot that was explicitly requested. The four hard gates stay mandatory. v3.0 YPP checks do not replace them, and they must also be complete before Scheduled or Public.

## Handoff

Pass the Unlisted/Private master, QA report, `<slug>.zh-Hant.srt`, and `<slug>.en.srt` to [`../06-packaging-and-upload/SKILL.md`](../06-packaging-and-upload/SKILL.md). Keep the video Unlisted or Private until gates 3 and 4 also PASS.
