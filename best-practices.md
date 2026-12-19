# Best practices (v2.2)

These standards apply to long-form videos and Shorts. Pull latest `main` first. Route work through `SKILL.md` and `skills/01-*` → `skills/06-*`. Apply [`skills/07-creative-evolution/SKILL.md`](./skills/07-creative-evolution/SKILL.md) before any creative change beyond the starter template.

## 1. Pacing follows channel tier

Pacing is not one-size-fits-all.

- **Tier A — Slow / Sleep & Ambient** (2–3h+): low-brightness calm visuals; slow subtle motion or crossfades every tens of seconds or at chapter boundaries. No 2–3s rapid cuts. No burned-in subtitles by default.
- **Tier B — Medium / Business, Finance & Educational Explainer** (8–20 min): meaningful visual progression every **4–8 seconds** — timelines, charts, brand/data comparisons, official/news screenshots, key callouts.
- **Tier C — Fast / Commentary, Recaps & All Shorts**: visual change every **2–4 seconds** — freeze-frames with yellow highlight/zoom callouts, short muted clips, side-by-side comparisons, progressive infographics. Shorts single-shot minimum **1.5–2.0 seconds**.

Shorts always use Tier C and a standalone script. Do not lazily clip a Short out of a long video.

## 2. First 30 seconds

Open with a retention hook: a concrete claim, a contrast, or a question the rest of the video answers. Spend AI image budget on the thumbnail and the first 15 seconds (90/10 rule). A new hook shape is a Module 07 experiment: one variable, cited niche pattern, 2-line rationale.

## 3. Voice and mix

- Use expressive narrative TTS (`edge-tts` or `kokoro-tts`). Avoid flat robotic reading.
- Mix with `scripts/mix_audio.py`: `sidechaincompress` ducking + two-pass `loudnorm`.
- Target **−14 to −18 LUFS** (script default **−16**).
- BGM must be copyright-free / commercially usable. Never use original movie or trailer music.
- Mute original clip audio by default. Exception: 2–3 seconds of punchline/meme audio, at most 1–2 times, then return to narration.

## 4. Hybrid visuals, style lock, and anti-jitter motion

Combine copyright-safe stock, graphics, freeze-frame callouts, short muted clips, side-by-side comparisons, and infographics from `scripts/render_visuals.py` (`kenburns`, `static`/`hold`, `callout`, `sidebyside`, `card`, `concat`).

A 30-second test clip must use the **exact same** rendering pipeline and visual style as the full video.

Anti-Flicker & Anti-Jitter Standard:

- Prefer a static hold over jittery motion.
- Never run raw-resolution FFmpeg `zoompan` or integer `crop()` for slow pan/zoom. Use 6x–8x supersampled `zoompan` (default 8x) or Pillow float-box `LANCZOS` via `scripts/render_visuals.py`.
- Burn subtitles after motion so text stays rock-steady.
- Avoid 0.4–0.8s micro-cuts and sudden framing/zoom jumps on the same image.

## 5. Subtitles

- Generate word-level times with `faster-whisper` or WhisperX from the final mix.
- Write ASS with `PlayResX`/`PlayResY`, **`WrapStyle: 0`**, bottom-center safe margins, and explicit single-line splitting.
- Never set `WrapStyle: 2` (that disables wrapping).
- Hard-burn with the FFmpeg `ass=` filter via `scripts/align_and_burn_subs.py` **after** picture motion is locked.
- Tier A skips burned-in subtitles by default.

## 6. Full-length QA

Run `scripts/full_video_qa.py` from `0:00` to the end:

- stream / duration / resolution / loudness
- stacked subtitle lines
- speech vs burned-in subtitle sync
- missing gaps and flash cues
- non-adjacent repeated clips
- background jitter and brightness flicker (on by default; `--skip-jitter` to disable)
  - fail if within-shot `>= 0.5 px` shifts occur `> 3.0` times/sec
  - fail if detrended cumulative amplitude exceeds `0.6 px`
  - fail if a non-cut luminance jump exceeds `3.0`

Then upload **Private** in YouTube Studio and confirm zero Content ID claims before publishing.

## 7. Packaging

Use a high-contrast thumbnail, a specific title, a description with chapters, and the channel’s region/language defaults (for English channels: United States + English (United States)). Keep a cadence safety valve: do not publish if QA or Content ID is unresolved.

## 8. Local TTS fallback

If online `edge-tts` fails (SSL/proxy/auth), switch to local `kokoro-tts`. The fallback voice must still pass the narrative-emotion check.

## 9. Creative evolution stays inside the quality floor

Skills `02`–`05` and `scripts/full_video_qa.py` are Layer 1. No experiment may add Content ID risk, jitter/flicker, stacked subtitles, repeated footage, or a preview-vs-full style mismatch.

Layer 2 allows craft to improve:

- Cite a concrete pattern from recent high-performing videos in the same niche. Write a 2-line rationale for the viewer pain point or retention drop.
- Change **one** creative element per video.
- Render any new visual style, effect, transition, or format as a 30-second test clip on the full-video pipeline. Reject awkward, noisy, or off-tone previews.
- After publish, compare 48–72h CTR and AVD/retention to the channel baseline. Promote a clear win; roll back a drop.

Keep an experiment log (hypothesis, source pattern, single change, 30s preview result, 48–72h outcome, promote/rollback). Record patterns, never channel names, handles, or URLs.
