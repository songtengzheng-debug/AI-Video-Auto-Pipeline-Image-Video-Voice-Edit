# 04 — Subtitles and Alignment (v2.2)

Fourth stage. Align speech and, when the tier requires it, hard-burn single-line subtitles.

## Tier A default

Tier A sleep/ambient videos **skip burned-in subtitles by default**. Still keep a sidecar caption file for the optional YouTube CC upload when speech is present.

Tier B and Tier C (including all Shorts) burn single-line subtitles.

Burn subtitles **after** Ken Burns or other motion. Picture must already be locked so the burned-in text stays rock-steady while the background moves. Never animate or crop a frame after the subtitle burn.

## Alignment

Preferred path:

1. Export the **final mixed** soundtrack (no burned subtitles yet).
2. Run `faster-whisper` (or WhisperX) with word timestamps.
3. Load audio as WAV in **20-second chunks** with **`vad_filter=False`** so music-backed narration is never dropped.
4. Write ASS, then hard-burn.

Do not estimate times by splitting the script. Do not align only the first 30 seconds.

## ASS rules

- Set explicit `PlayResX` and `PlayResY` to the video size.
- Set **`WrapStyle: 0`** (smart wrapping enabled).
- **Never set `WrapStyle: 2`**. In ASS, WrapStyle 2 **disables wrapping**, which causes overflow, stacked boxes, and lines running off the frame.
- Force **single-line** cues with explicit max-character splitting:
  - CJK: ≤ 16 characters per cue
  - Latin: ≤ 42 characters per cue (or equivalent visual width)
- Bottom-center alignment, safe margins, white fill, dark outline.
- Non-overlapping timestamps.
- Minimum display duration 0.60 seconds.
- Overflow becomes the next cue, never a second on-screen line.

Hard-burn with the FFmpeg `ass=` filter so playback cannot drift from a sidecar-only track.

## `scripts/align_and_burn_subs.py`

From Whisper:

```bash
python3 scripts/align_and_burn_subs.py \
  --audio mix.wav \
  --video picture.mp4 \
  --ass subs.ass \
  --out burned.mp4 \
  --language en
```

From an existing cue file (no Whisper weights required):

```bash
python3 scripts/align_and_burn_subs.py \
  --from-cues cues.json \
  --video picture.mp4 \
  --ass subs.ass \
  --out burned.mp4
```

`--from-cues` accepts JSON (`[{start, end, text}, ...]`) or SRT.

Burn an existing ASS file:

```bash
python3 scripts/align_and_burn_subs.py --burn-only --video picture.mp4 --ass subs.ass --out burned.mp4
```

The writer refuses `WrapStyle: 2` and refuses multi-line events.

## Failure modes this stage exists to stop

- subtitle drift
- multi-line bursts
- stacked boxes
- missing segments
- source labels covering the spoken line

## Handoff

Deliver the burned (or Tier A unburned) master to [`../05-qa-and-copyright/SKILL.md`](../05-qa-and-copyright/SKILL.md).
