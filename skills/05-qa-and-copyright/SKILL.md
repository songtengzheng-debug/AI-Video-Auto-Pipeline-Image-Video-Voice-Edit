# 05 — QA and Copyright (v2.2)

Fifth stage. Nothing ships without a full-length automated gate **and** a Private YouTube Studio copyright check.

This stage is part of the Module 07 Layer 1 quality floor. A creative experiment still needs a full-length `scripts/full_video_qa.py` pass and a clean Private copyright check. See [`../07-creative-evolution/SKILL.md`](../07-creative-evolution/SKILL.md).

## Full-length automated QA

Inspect the finished file from `0:00` to the end. A 30-second preview is not QA.

```bash
python3 scripts/full_video_qa.py \
  --video final.mp4 \
  --out qa-out \
  --language en
```

Tier A sleep/ambient (no burned-in subtitles):

```bash
python3 scripts/full_video_qa.py \
  --video final.mp4 \
  --out qa-out \
  --language en \
  --skip-subtitles
```

Useful flags:

- `--language zh|en|auto`
- `--skip-subtitles` for Tier A
- `--no-whisper` skip speech alignment
- `--no-ocr` skip RapidOCR
- `--skip-jitter` skip background jitter / brightness flicker (off by default)
- `--jitter-seconds 30` native-fps analysis budget (`0` = full video)
- `--expect-aspect 16:9|9:16|any`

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

Jitter and flicker metrics are written into `report.json` and `report.md`.

The script writes `report.json`, `report.md`, and `proof_*.jpg` into `--out`. Exit code **1** means critical failure. Exit code **0** means pass.

Also spot-check the proof frames at start, midpoint, and end. Confirm the last spoken line is intact.

If QA fails, fix the root cause across the whole timeline and re-run. Do not patch only the opening. Jitter failures are repaired by re-rendering with supersampled Ken Burns or a static hold, then burning subtitles again.

## Mandatory Private upload

After local QA passes:

1. Upload the master as **Private** in YouTube Studio.
2. Open the copyright / checks page.
3. Confirm **zero Content ID claims** and **zero copyright restrictions**.
4. Only then schedule or publish.

Muted official trailers can still trigger visual Content ID. If a claim appears, replace the offending picture or music and repeat the Private check.

## Handoff

Pass the cleared master and QA report to [`../06-packaging-and-upload/SKILL.md`](../06-packaging-and-upload/SKILL.md).
