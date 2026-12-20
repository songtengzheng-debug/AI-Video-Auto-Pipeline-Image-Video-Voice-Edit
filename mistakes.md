# Failure modes (v3.1 — do not repeat)

These are verified production failures. Long-form and Shorts both inherit every item. After a fix lands in this repository, later videos must keep the fix.

1. **Repeating the same clip**
   - Fetch new footage, add a still with motion, or change the shot. Do not loop one clip to fill time.
   - Check the asset list before concat. `scripts/full_video_qa.py` flags non-adjacent repeated visuals.

2. **Audio / subtitle drift and silent tails**
   - Do not slice narration into pieces and hand-apply offsets.
   - Do not estimate subtitle times per segment.
   - Align from the final mixed soundtrack, then inspect the ending, not only the first 30 seconds.

3. **Truncated last syllable**
   - Leave at least 0.3 seconds of natural tail after each narration segment.
   - Do not eat the last word with a fade-out.
   - Do not use a blind `ffmpeg -shortest` that cuts the last sentence.

4. **Source labels covering narration subtitles**
   - Clip-source labels stay small in a corner. They must never replace the spoken-line subtitle.

5. **Subtitles covering charts or key numbers**
   - Burn bottom-center single-line subtitles with safe margins. Keep years, axes, and callouts readable.

6. **Fake QA**
   - A single alignment score, a file-exists check, or probing an unfinished render is not QA.
   - Run `scripts/full_video_qa.py` on the finished file from `0:00` to the end.

7. **Missing or single-language YouTube CC track**
   - After hard-burn (Tier B/C), upload **both** `<slug>.zh-Hant.srt` and `<slug>.en.srt` in YouTube Studio → Subtitles (字幕).
   - Tier A sleep/ambient skips burned-in subtitles by default; still upload both CC tracks when speech is present.
   - The same dual-track rule applies to Shorts.
   - Primary language stays burned on screen. Dual CC lets viewers toggle the secondary language and indexes both languages. v3.1 dubs sit beside this rule; they do not replace it.

8. **Delivery without links**
   - After scheduling, post the one-line confirmation: `Scheduled Long (<YYYY-MM-DD HH:MM TZ>): <YouTube URL> — QA PASS (Copyright 0, ZH+EN CC)` or the matching `Scheduled Short:` line. Use `Published Long:` / `Published Short:` only if published immediately. Do not report completion without the YouTube link.

9. **Long playback of official trailers or copyrighted footage**
   - Even muted, looping studio trailers can trigger visual Content ID across the runtime and limit monetization.
   - Dynamic copyrighted clips are 1–3 second inserts only. Never loop them past 6 seconds. Never play official trailers as continuous B-roll.

10. **Fixing only the first 1–2 minutes**
    - Reviewers often watch the opening first. Repair the root cause from `0:00` to the end, then re-run full QA.

11. **Multi-line subtitle bursts**
    - Unbounded wrapping stacks lines and covers the frame.
    - Burn **single-line** cues. Split overflow into the next cue.
    - CJK: ≤ 16 characters per line. Latin: ≤ 42 characters, or equivalent visual width.
    - ASS must set `WrapStyle: 0`. **`WrapStyle: 2` disables wrapping** and causes overflow.

12. **Preview vs full-video bait-and-switch**
    - A 30-second test clip must use the exact same rendering pipeline and visual style as the full video.
    - Do not preview with high-quality stills and finish with a cheaper substitute look.

13. **One-size-fits-all pacing**
    - Do not force 2–3 second cuts onto Tier A sleep/ambient videos.
    - Do not leave Tier C commentary or Shorts on a static frame for 8+ seconds.
    - Lock the tier in `script.json` and follow [`skills/01-script-and-pacing/SKILL.md`](./skills/01-script-and-pacing/SKILL.md).

14. **Copyrighted music or unmuted source audio**
    - Never use original movie, trailer, or commercial soundtrack music.
    - Original clip audio stays muted unless a 2–3 second punchline/meme exception applies.

15. **Legacy regression**
    - Always `git pull` latest `main` at the start of every scheduled run and before a new video.
    - Do not revive hardcoded timings, retired scripts, or the v1.x one-size pacing rule.

16. **Integer-pixel Ken Burns jitter / background flicker**
    - Raw-resolution FFmpeg `zoompan` or integer `crop()` rounds subpixel camera motion every 2–3 frames and paints a ~0.85–1.0 px sawtooth wobble across the background.
    - Render slow pan/zoom only through `scripts/render_visuals.py` (6x–8x supersampled `zoompan` or Pillow float-box `LANCZOS`). Prefer `static` / `hold` when stillness beats motion.
    - Burn subtitles after motion. Do not use 0.4–0.8s micro-cuts or sudden scale jumps on the same still. Shorts shots stay at least 1.5–2.0 seconds.
    - `scripts/full_video_qa.py` fails the master if jitter jumps exceed 3.0/sec, detrended amplitude exceeds 0.6 px, or a non-cut luminance jump exceeds 3.0.

17. **Unguarded creative gimmicks**
    - Do not add random effects, clutter, or a five-way restyle because a video “felt stale.”
    - Follow [`skills/07-creative-evolution/SKILL.md`](./skills/07-creative-evolution/SKILL.md): cite a same-niche retention pattern, change one variable, pass a 30-second preview on the full-video pipeline, then promote or rollback from 48–72h CTR and AVD.
    - Layer 1 stays locked: zero Content ID claims, zero jitter/flicker, single-line synced primary-language subtitles, dual `zh-Hant` + `en` CC tracks, zero unintentional repeated footage, preview-vs-full style lock, and the Unlisted/Private self-QA gate.

18. **Broken bilingual SRT pair**
    - Do not ship a video with only one `.srt`, mismatched cue counts, drifted timestamps, empty cues, placeholder text, or word-for-word untranslated lines.
    - Keep `<slug>.zh-Hant.srt` and `<slug>.en.srt` on the same cue grid. Validate with `scripts/check_bilingual_srt.py` before upload.
    - Never burn stacked bilingual (Chinese + English together) hard-subs onto the video frame. Burn ONLY the channel’s single primary language as clean single-line hard-subs (Tier A sleep skips hard-subs). Always upload BOTH `zh-Hant` and `en` `.srt` CC tracks.

19. **Publishing before the four hard gates PASS**
    - Do not set visibility to Scheduled or Public while the upload is still raw, while `full_video_qa.py` or `check_bilingual_srt.py` failed, while Checks (Copyright) shows any issue, or while either CC track is missing.
    - Diagnose the exact failure and timestamp, fix the root cause, re-render or re-upload, and re-run until all 4 gates PASS.

20. **Waiting for an external manager after gates PASS**
    - Once all 4 hard gates PASS on T-1, set visibility to **Scheduled (`排程`)** for the next-day prime-time slot. Do not park a cleared video Unlisted or Private waiting for human or supervisor-bot approval. Use immediate Public only for an explicitly requested same-day catch-up.
    - Do not leave T-1 production unfinished and then rush a same-day raw Public upload. Pre-produce, QA, and schedule one day ahead.

21. **Ignoring the underperformance safety valve**
    - Do not keep uploading long videos after 2 consecutive underperformers with near-zero impressions or very low CTR/retention.
    - Pause long-video uploads for 1 day or slow to recovery cadence, run a Module 07 audit on thumbnails/titles/hooks, fix packaging, then resume.

22. **Generic / template-mass-produced scripts**
    - Do not ship Wikipedia summaries, straight plot retellings, or a reusable outline that any competitor in the niche could narrate unchanged.
    - Before drafting, write the Pre-Script 3 Non-Generic Seeds. After drafting, pass the Line-Out Test (劃線測試 ≥ 30% uniqueness). Synonym-swapping generic sentences does not pass. See [`skills/08-personal-ip-and-anti-template/SKILL.md`](./skills/08-personal-ip-and-anti-template/SKILL.md).

23. **Repeating the same blueprint, hook, or opening visual rhythm**
    - Do not rebuild every video from one frozen template, and do not randomize the channel fingerprint to fake variety.
    - Keep the 20% IP core locked. Rotate the four narrative blueprints. Never use the same `A/B/C/D` code, hook type, or opening visual rhythm on two consecutive videos. Log the code in the channel-local ledger.

24. **Cloned competitor titles and skipped synthetic-content disclosure**
    - Do not lock a title that copies the Top-20 formulas for the main keyword, including generic “How to” clones.
    - On upload, complete the YouTube Studio Altered / Synthetic content disclosure check. Check the box when realistic AI visuals or realistic synthetic voices depict real people, events, or scenes that could be mistaken for real footage. Do not over-check stylized animation, stick figures, text/data cards, or clearly stylized illustrations.

25. **Shorts hard-subs under the YouTube UI**
    - Do not leave 9:16 ASS at the default `MarginV = 72`. That band collides with the Shorts title/description bar, and the right rail can cover the line.
    - Override margins before burn-in and keep the spoken line inside the cautious safe box. See [`skills/specialists/shorts-safe-zone-and-export-qa/SKILL.md`](./skills/specialists/shorts-safe-zone-and-export-qa/SKILL.md).

26. **Turnkey automation without the monetization wrapper**
    - Do not publish a kit-generated Short or long-form master just because the assembler finished.
    - Inject a unique IP Bible, the 30% Line-Out Test, `full_video_qa.py`, and dual ZH/EN CC. See [`skills/specialists/turnkey-channel-pipelines/SKILL.md`](./skills/specialists/turnkey-channel-pipelines/SKILL.md).

27. **Specialist craft that breaks the quality floor**
    - Do not import karaoke captions, stacked bilingual hard-subs, looping gameplay plates, or integer-pixel camera snaps from an upstream skill.
    - Core `01`–`08` win on every conflict. Load specialists from the Channel Archetype table in [`SKILL.md`](./SKILL.md).

28. **Weak Shorts hook locked because the wording was polished**
    - Do not ship a 3-second hook that scores under **6/10**. If all five candidates score under 6, rewrite the topic angle. See [`skills/specialists/shorts-hooks-and-muse-os/SKILL.md`](./skills/specialists/shorts-hooks-and-muse-os/SKILL.md).

29. **Invented or one-source load-bearing numbers**
    - Do not put a headline number, chart value, or analytics figure on screen without two independent sources checked this session. Unknown stays unknown. See [`skills/specialists/documentary-and-whatif-explainer/SKILL.md`](./skills/specialists/documentary-and-whatif-explainer/SKILL.md).

30. **Chinese captions split mid-word or timed from guessed offsets**
    - Do not chop `zh-Hant` cues at a fixed character count or estimate scene times from the script. Measure the voiceover first and split by natural clause. See [`skills/specialists/chinese-audio-first-narration/SKILL.md`](./skills/specialists/chinese-audio-first-narration/SKILL.md).

31. **Stickman props named but never shown, or a key written into a deliverable**
    - Every mentioned prop must appear on screen. Do not store or embed a voice API key in a file or HTML page. Use Skill 02. See [`skills/specialists/stickman-and-2d-explainer/SKILL.md`](./skills/specialists/stickman-and-2d-explainer/SKILL.md).

32. **Repetitive overlay / HUD template**
    - Do not stamp one fixed overlay frame — same corner badge, same headline box, same fake decorative chart, same bottom progress bar — onto every cut.
    - Restyle the picture for the spoken beat. `scripts/full_video_qa.py` flags persistent corner or bottom overlays across scene cuts.

33. **Solid-color text-swap opening**
    - Do not open with more than 10 seconds of plain solid-color title cards or text-swap slides.
    - Real visual storytelling, custom scene art, or documentary imagery must appear within the first 3 seconds.

34. **Fake decorative charts and unrelated stock**
    - Do not draw a chart, map, or timeline unless it plots real verified data from the narration.
    - Every clip or generated scene must depict the person, place, object, era, or metaphor being spoken right then. Generic filler fails.

35. **Forced daily longs on a new channel**
    - Do not force 1 long video per day across every genre.
    - Sleep / ambient 3–4h longs publish every 3–4 days. Deep narrative 12–25m longs publish every 2 days. Fast stick-figure / psychology 8–12m longs publish every 1–2 days. Shorts stay standalone and daily as the cadence table in Skill 06 describes.

36. **Skipping free Auto-Dubbing or dubbing over a finished mix**
    - Do not leave YouTube Studio Auto-Dubbing off when the channel is eligible.
    - Do not invent languages Studio does not offer for that primary language.
    - Do not mix a foreign TTS take onto `mix.wav`. Archive `bgm_sfx_only.wav` at mix time and dub onto that stem.
    - Do not upload a custom dub on top of an existing auto-dub. Delete the auto-dub for that language first.
    - Do not use paid dubbing SaaS, Sollo, Skool, or any other paid promo tool.

37. **Changing the subtitle rule because dubs exist**
    - Do not burn stacked bilingual hard-subs, and do not add foreign-language hard-subs onto the picture.
    - Keep ONLY single primary-language hard-subs (Tier A Bible Sleep skips hard-subs) plus dual `zh-Hant` and `en` `.srt` CC tracks.

38. **Generic slideshows instead of original programmatic scenes**
    - Do not ship a generic AI slideshow or stock-collage master when the beat needs a map, chart, timeline, schematic, or stick-figure acting.
    - Render HTML/SVG/GSAP/Canvas scenes through `scripts/render_html_scene.py` at 30fps from absolute time.
    - Do not stamp one identical HTML template across consecutive scenes or videos.
    - Do not import kinetic HTML explainers into Tier A Bible Sleep longs.
    - Do not use paid animation SaaS.
