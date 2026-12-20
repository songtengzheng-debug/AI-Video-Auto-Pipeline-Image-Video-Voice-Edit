# Best practices (v3.1)

These standards apply to long-form videos and Shorts. Pull latest `main` at the start of every scheduled run. Route work through `SKILL.md` and `skills/01-*` → `skills/06-*`. Apply [`skills/07-creative-evolution/SKILL.md`](./skills/07-creative-evolution/SKILL.md) before any creative change beyond the starter template. Apply [`skills/08-personal-ip-and-anti-template/SKILL.md`](./skills/08-personal-ip-and-anti-template/SKILL.md) on every video. Load the matching specialists from the Channel Archetype table in [`SKILL.md`](./SKILL.md). Each agent is its own QA gatekeeper and publisher.

## 1. Pacing follows channel tier

Pacing is not one-size-fits-all.

- **Tier A — Slow / Sleep & Ambient** (2–3h+): low-brightness calm visuals; slow subtle motion or crossfades every tens of seconds or at chapter boundaries. No 2–3s rapid cuts. No burned-in subtitles by default.
- **Tier B — Medium / Business, Finance & Educational Explainer** (8–25 min): meaningful visual progression every **4–8 seconds** — reconstructions, maps, verified charts, documents, comparisons, key callouts. A chart appears only for verified spoken data.
- **Tier C — Fast / Commentary, Recaps & All Shorts**: visual change every **2–4 seconds** — freeze-frames with yellow highlight/zoom callouts, short muted clips, side-by-side comparisons, progressive infographics. Shorts single-shot minimum **1.5–2.0 seconds**.

Shorts always use Tier C and a standalone script. Do not lazily clip a Short out of a long video.

## 2. First 30 seconds

Open with a retention hook: a concrete claim, a contrast, or a question the rest of the video answers. Real scene art, custom illustration, or documentary imagery must appear within the first 3 seconds. Do not open with more than 10 seconds of plain solid-color text-swap title cards. Spend scarce generation budget on the thumbnail and the first 15 seconds (90/10 rule), and pair generation with the public `AI-` free-quota skill so the pipeline stays at zero spend. A new hook shape is a Module 07 experiment: one variable, cited niche pattern, 2-line rationale.

Shorts also load [`skills/specialists/shorts-hooks-and-muse-os/SKILL.md`](./skills/specialists/shorts-hooks-and-muse-os/SKILL.md): 3-layer hook, five candidates scored 0–10, lock at **≥ 6/10**. If every candidate scores under 6, rewrite the topic angle.

## 3. Voice and mix

- Use expressive narrative TTS (`edge-tts` or `kokoro-tts`). Avoid flat robotic reading.
- Mix with `scripts/mix_audio.py`: `sidechaincompress` ducking + two-pass `loudnorm`. Always pass `--bed-out bgm_sfx_only.wav`.
- Target **−14 to −18 LUFS** (script default **−16**).
- BGM must be copyright-free / commercially usable. Never use original movie or trailer music.
- Mute original clip audio by default. Exception: 2–3 seconds of punchline/meme audio, at most 1–2 times, then return to narration.
- Archive `bgm_sfx_only.wav` (music + SFX, no narration) beside every master so a later foreign-language dub can be mixed without vocal bleed.
- Winning videos upgrade the top 2–3 foreign languages with free `edge-tts` / `kokoro-tts` mixed through `scripts/mix_dub.py`. Paid dubbing SaaS is forbidden.

## 4. Hybrid visuals, style lock, and anti-jitter motion

Combine copyright-safe stock that matches the spoken beat, graphics, freeze-frame callouts, short muted clips, side-by-side comparisons, infographics from `scripts/render_visuals.py` (`kenburns`, `static`/`hold`, `callout`, `sidebyside`, `card`, `concat`), and original HTML/SVG/GSAP/Canvas scenes from `scripts/render_html_scene.py`. Invent genre-true pictures: cinematic historical art, documentary reconstructions, custom maps, stick-figure humor, survival schematics, or ambient nature for sleep. Tier B Stickman, Business Downfalls, History Maps/Timelines, Survival Schematics, and World Mysteries should use programmatic scenes on diagram beats. Tier A Bible Sleep keeps painterly / ambient visuals. Restyle every HTML scene. Do not stamp one identical template.

v2.8 hard bans:

- Do not stamp one HUD/overlay frame across consecutive scenes.
- Do not open with more than 10 seconds of plain solid-color text-swap slides.
- Do not draw fake decorative charts. Plot verified narration data only, and style the graphic fresh for that beat.
- Do not drop in semantically unrelated stock.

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
- Hard-burn the channel primary language with the FFmpeg `ass=` filter via `scripts/align_and_burn_subs.py` **after** picture motion is locked: Traditional Chinese `zh-Hant` on Chinese channels, English `en` on English channels.
- Export the aligned primary `.srt` with `--srt`. Translate cue-for-cue into the secondary language without changing timestamps.
- Keep both `<slug>.zh-Hant.srt` and `<slug>.en.srt` for every long-form video and every Short with speech. Cue counts must match 1:1. Translations stay natural and idiomatic.
- Validate the pair with `scripts/check_bilingual_srt.py` and also pass `--zh-srt --en-srt` to `scripts/full_video_qa.py`. Both must return PASS.
- Tier A skips burned-in subtitles by default, and still keeps both CC tracks when speech is present.
- Never burn stacked bilingual (Chinese + English together) hard-subs onto the video frame. Burn ONLY the channel’s single primary language as clean single-line hard-subs (Tier A sleep skips hard-subs). Always upload BOTH `zh-Hant` and `en` `.srt` CC tracks so viewers in either language can toggle captions cleanly. v3.1 dubs do not change this rule.
- Shorts / 9:16: override ASS margins before burn-in so the single-line hard-sub clears the YouTube Shorts title/description bar, right-side action rail, and CC overlay. See [`skills/specialists/shorts-safe-zone-and-export-qa/SKILL.md`](./skills/specialists/shorts-safe-zone-and-export-qa/SKILL.md).

## 6. Full-length QA and the four hard gates

Run `scripts/full_video_qa.py` from `0:00` to the end:

- stream / duration / resolution / loudness
- stacked subtitle lines
- speech vs burned-in subtitle sync
- missing gaps and flash cues
- non-adjacent repeated clips
- visual variety / anti-template (on by default; `--channel-tier A` keeps sleep holds warning-only; `--skip-visual-variety` to disable)
- background jitter and brightness flicker (on by default; `--skip-jitter` to disable)
  - fail if within-shot `>= 0.5 px` shifts occur `> 3.0` times/sec
  - fail if detrended cumulative amplitude exceeds `0.6 px`
  - fail if a non-cut luminance jump exceeds `3.0`
- bilingual SRT gate (`--zh-srt` + `--en-srt`): 1:1 cue count, timestamp drift ≤ 0.05s, no empty/placeholder cues, CJK in `zh-Hant`, Latin letters in `en`

Then run `scripts/check_bilingual_srt.py` as its own PASS gate. Upload **Unlisted** or **Private** in YouTube Studio. Confirm Checks (Copyright) shows 0 issues / no Content ID claims, and upload both `zh-Hant` and `en` CC tracks. If any of the 4 gates fails, diagnose the exact failure and timestamp, fix the root cause, re-render or re-upload, and re-run until all 4 PASS. Finish this on T-1. Then set visibility to **Scheduled (`排程`)** for the next-day prime-time slot. Use immediate Public only for an explicitly requested same-day catch-up.

## 7. Packaging, T-1 scheduled publish, and cadence

Use a high-contrast thumbnail, a specific title, a description with chapters, and the channel’s region/language defaults (for English channels: United States + English (United States); for Chinese channels: Traditional Chinese). In YouTube Studio → Subtitles (字幕), upload both Chinese (Traditional) and English `.srt` tracks for long-form videos and Shorts. Dual CC keeps the primary language on screen, lets viewers toggle the secondary language, and indexes both languages in search. Also enable free YouTube Auto-Dubbing for every language Studio offers, keep review-before-publish off or fast-checked, and add localized titles/descriptions for the top target markets.

Keep visibility Unlisted or Private until all 4 hard gates PASS on T-1. Then schedule yourself for the next-day prime-time slot and post one line: `Scheduled Long (<YYYY-MM-DD HH:MM TZ>): <YouTube URL> — QA PASS (Copyright 0, ZH+EN CC)` or the matching `Scheduled Short:` line. Use `Published Long:` / `Published Short:` only if published immediately.

Keep the differentiated cadence in Skill 06. Quality beats a forced daily long. Sleep / ambient 3–4h: 1 long every 3–4 days + 1 daily Short. Deep narrative 12–25m: 1 long every 2 days + 1–2 daily Shorts. Fast stick-figure / psychology 8–12m: 1 long every 1–2 days + 2 daily Shorts. Track 48–72h CTR and retention, and honor the safety valve: do not publish if QA, bilingual SRT, missing CC tracks, or Content ID is unresolved. If 2 consecutive long videos underperform, pause long-video uploads for 1 day or slow to recovery cadence, run a Module 07 packaging audit, fix thumbnails/titles/hooks, then resume.

## 8. Local TTS fallback

If online `edge-tts` fails (SSL/proxy/auth), switch to local `kokoro-tts`. The fallback voice must still pass the narrative-emotion check.

## 9. Creative evolution stays inside the quality floor

Skills `02`–`05` and `scripts/full_video_qa.py` are Layer 1. No experiment may add Content ID risk, jitter/flicker, stacked subtitles, dropped bilingual CC tracks, repeated footage, or a preview-vs-full style mismatch.

Layer 2 allows craft to improve:

- Cite a concrete pattern from recent high-performing videos in the same niche. Write a 2-line rationale for the viewer pain point or retention drop.
- Change **one** creative element per video.
- Render any new visual style, effect, transition, or format as a 30-second test clip on the full-video pipeline. Reject awkward, noisy, or off-tone previews.
- After publish, compare 48–72h CTR and AVD/retention to the channel baseline. Promote a clear win; roll back a drop.

Keep an experiment log (hypothesis, source pattern, single change, 30s preview result, 48–72h outcome, promote/rollback). Record patterns, never channel names, handles, or URLs.

## 10. Personal IP, anti-template rotation, and monetization guardrails

Instantiate [`templates/IP_BIBLE.template.md`](./templates/IP_BIBLE.template.md) once per channel as local `IP_BIBLE.md`. Keep **20% Fixed IP Core + 80% Modular Lego Rotation**.

- Lock the fingerprint: distinct host persona and stance, signature opening tone and catchphrases, 2 primary + 1 accent palette, thumbnail layout signature, character/mascot consistency where used, 1-second sonic signature, one proprietary signature segment, and a living comment loop that answers 1 real viewer comment from previous videos. Ban generic neutral “AI assistant” tone.
- Pre-define four narrative blueprints (`A` Cold-Open Mystery / Reverse Chronology, `B` Head-to-Head Contrast / Versus, `C` Turning-Point Timeline Anatomy, `D` Myth-Busting / Hidden Mistake Breakdown) and reuse visual bricks (data card, split-screen compare, map/timeline, primary clip/illustration). Never repeat the same blueprint, hook type, or opening visual rhythm on two consecutive videos. Log `A/B/C/D` in the local ledger.
- Before drafting, write 3 non-generic seeds: stance, concrete contrast/number/rare detail, and a real-world takeaway or comment tie-in. Ban Wikipedia summaries and straight plot retellings.
- After drafting, run the matching ZH/EN humanize specialist, then the Line-Out Test (劃線測試). At least 30% of the script must remain unique to this channel. Synonym-swapping generic sentences does not pass.
- Every load-bearing number needs two independent sources in a Claim Ledger. Missing analytics stay unknown. See [`skills/specialists/documentary-and-whatif-explainer/SKILL.md`](./skills/specialists/documentary-and-whatif-explainer/SKILL.md).
- Chinese narrated channels lock scene timings to measured voiceover and split captions by natural clause. See [`skills/specialists/chinese-audio-first-narration/SKILL.md`](./skills/specialists/chinese-audio-first-narration/SKILL.md).
- Before locking a title, inspect the top ~20 YouTube results for the main keyword and differentiate the angle.
- On upload, complete the YouTube Studio Altered / Synthetic content disclosure check for realistic AI visuals or realistic synthetic voices of real people/events/scenes. Stylized animation, stick figures, text/data cards, and clearly stylized illustrations do not require over-checking.
