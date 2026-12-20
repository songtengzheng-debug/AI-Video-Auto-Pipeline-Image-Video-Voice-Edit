# 04 — Subtitles and Alignment (v3.1)

Fourth stage. Align speech, hard-burn the channel primary language when the tier requires it, and emit timestamp-synced Traditional Chinese plus English YouTube CC tracks.

This bilingual subtitle standard applies to **every channel**, **every long-form video**, and **every Short**. v3.1 keeps dual `zh-Hant` + `en` CC `.srt` tracks as a non-negotiable guardrail. Multi-language audio dubs do **not** change this rule.

## Bilingual subtitle standard

Two layers stay separate:

1. **On-screen hard-sub (burned-in):** burn only the channel **primary language**.
   - Chinese channels: Traditional Chinese (`zh-Hant`)
   - English channels: English (`en`)
2. **YouTube Studio CC tracks:** always generate and keep **both**
   - `<slug>.zh-Hant.srt` — natural idiomatic Traditional Chinese
   - `<slug>.en.srt` — natural idiomatic English

Hard-sub keeps the picture readable in the channel language. Dual CC lets bilingual or international viewers toggle the secondary language, lets YouTube search index both languages, and keeps a clean 1:1 cue grid beside v3.1 Multi-Language Audio dubs.

**Subtitle rule (unchanged):** burn ONLY the channel’s single primary language as clean single-line hard-subs (Tier A Bible Sleep skips hard-subs). Always upload BOTH `zh-Hant` and `en` `.srt` CC tracks in YouTube Studio. Never burn stacked bilingual hard-subs. Foreign-language dubs do not add extra hard-sub languages onto the picture.

### Hard-sub rules (unchanged)

Tier A sleep/ambient videos **skip burned-in subtitles by default**. Still generate both `.srt` files when speech is present.

Tier B and Tier C (including all Shorts) burn single-line primary-language subtitles.

Burn subtitles **after** Ken Burns or other motion. Picture must already be locked so the burned-in text stays rock-steady while the background moves. Never animate or crop a frame after the subtitle burn.

Keep every existing hard-sub rule: single-line, no awkward wrapping or overflow, safe margins, exact audio alignment, zero missing lines.

### Dual `.srt` rules

Every video with speech, long-form and Shorts, must keep two files:

| File | Language | Studio upload label |
| --- | --- | --- |
| `<slug>.zh-Hant.srt` | Traditional Chinese, natural idiomatic `zh-Hant` | Chinese (Traditional) / `zh-Hant` / `zh-TW` |
| `<slug>.en.srt` | English, natural idiomatic `en` | English / `en` |

Both files must have:

- exact **1:1 cue count**
- matching start/end timestamps (QA tolerance ≤ 0.05s)
- natural idiomatic translation, never robotic word-for-word
- zero empty cues
- zero missing lines
- zero placeholder text (`TODO`, `TBD`, `[untranslated]`)

Build the primary-language SRT from the aligned cues. Translate **cue-for-cue**. Copy timestamps; do not retime the secondary track.

## Alignment

Preferred path:

1. Export the **final mixed** soundtrack (no burned subtitles yet).
2. Run `faster-whisper` (or WhisperX) with word timestamps.
3. Load audio as WAV in **20-second chunks** with **`vad_filter=False`** so music-backed narration is never dropped.
4. Write ASS for the hard-sub, export the primary `.srt` with `--srt`, then hard-burn when the tier requires it.
5. Translate the primary SRT into the secondary language without changing cue count or timestamps.
6. Run `scripts/check_bilingual_srt.py` (or the bilingual flags on `scripts/full_video_qa.py`) before handoff.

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

Burn only the primary language. Do not hard-burn both languages as stacked dual lines.

## `scripts/align_and_burn_subs.py`

From Whisper, English primary language:

```bash
python3 scripts/align_and_burn_subs.py \
  --audio mix.wav \
  --video picture.mp4 \
  --ass subs.ass \
  --srt my-video.en.srt \
  --out burned.mp4 \
  --language en
```

From Whisper, Traditional Chinese primary language:

```bash
python3 scripts/align_and_burn_subs.py \
  --audio mix.wav \
  --video picture.mp4 \
  --ass subs.ass \
  --srt my-video.zh-Hant.srt \
  --out burned.mp4 \
  --language zh-Hant
```

From an existing cue file (no Whisper weights required):

```bash
python3 scripts/align_and_burn_subs.py \
  --from-cues cues.json \
  --video picture.mp4 \
  --ass subs.ass \
  --srt my-video.en.srt \
  --out burned.mp4 \
  --language en
```

`--from-cues` accepts JSON (`[{start, end, text}, ...]`) or SRT.

`--srt` writes the aligned primary-language SubRip file from the same cues used for ASS burn-in. Keep that file; it is the source for the matching secondary-language translation.

Tier A (no hard-sub): still export the primary `.srt`. Omit `--out` if nothing should be burned.

```bash
python3 scripts/align_and_burn_subs.py \
  --from-cues cues.json \
  --ass subs.ass \
  --srt my-video.zh-Hant.srt \
  --language zh-Hant
```

Burn an existing ASS file:

```bash
python3 scripts/align_and_burn_subs.py --burn-only --video picture.mp4 --ass subs.ass --out burned.mp4
```

The writer refuses `WrapStyle: 2` and refuses multi-line events.

## Bilingual SRT QA

```bash
python3 scripts/check_bilingual_srt.py \
  --zh-srt my-video.zh-Hant.srt \
  --en-srt my-video.en.srt
```

The checker is zero-extra-dependency. It fails on missing/invalid UTF-8 files, cue-count mismatch, timestamp drift > 0.05s, non-monotonic or non-positive cues, empty or placeholder text, and language-insane tracks (`zh-Hant` with no CJK, `en` with no Latin letters).

## Failure modes this stage exists to stop

- subtitle drift
- multi-line bursts
- stacked boxes
- missing segments
- source labels covering the spoken line
- hard-burning the secondary language, or stacking both languages on screen
- uploading only one YouTube CC track
- bilingual SRT pairs with mismatched cue counts or drifted timestamps
- empty, placeholder, or word-for-word untranslated cues

## Handoff

Deliver the burned (or Tier A unburned) master plus `<slug>.zh-Hant.srt` and `<slug>.en.srt` to [`../05-qa-and-copyright/SKILL.md`](../05-qa-and-copyright/SKILL.md).
