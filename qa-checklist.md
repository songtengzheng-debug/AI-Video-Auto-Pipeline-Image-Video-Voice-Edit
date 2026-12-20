# Delivery and publish checklist (v3.1)

Every long-form video and every Short must pass every item before Scheduled (`排程`) or Public. One miss blocks delivery. The producing agent is its own QA gatekeeper and publisher. Finish production, Unlisted/Private upload, and all 4 hard gates on T-1, the day before the target publish date.

## Start

- [ ] Latest `main` pulled at the start of the scheduled run (`git pull --ff-only origin main`) and `SKILL.md` plus `skills/01-*` → `skills/06-*` followed. Module 07 applied if craft departed from the starter template. Module 08 applied on every video. Matching specialists loaded from the Channel Archetype table in `SKILL.md`.
- [ ] No legacy workflow, hardcoded timings, or unverified scripts.
- [ ] Channel-local `IP_BIBLE.md` exists (copied from `templates/IP_BIBLE.template.md`). 20% fingerprint locked: persona, stance, opening tone, catchphrases, 2 primary + 1 accent palette, thumbnail signature, sonic signature, proprietary segment, comment loop. No generic “AI assistant” tone. Local bible defines **5–10 title sentence patterns** and **2–3 thumbnail compositions**.
- [ ] Pre-Script 3 Non-Generic Seeds written: (a) editorial stance / counter-intuitive insight, (b) concrete contrast / number / rare detail, (c) real-world takeaway or viewer-comment tie-in. No Wikipedia summary or straight plot retelling.
- [ ] Narrative blueprint `A/B/C/D` chosen and rotated. Same blueprint, hook type, or opening visual rhythm was **not** used on the previous video. The chosen blueprint appears **at most 2 times in the last 4 videos**.
- [ ] 1-sentence story skeleton (`protagonist + conflict + resolution`) recorded and compared against the channel’s last 20 videos. Same story beat with only a swapped location, brand, or historical figure was rejected and re-angled.
- [ ] Every claim or hook promised by the planned title and thumbnail is paid off within the **first 30 seconds** and backed by real substance. No sensationalized fear-mongering or unsatisfying / off-putting clickbait.
- [ ] Tier A sleep / spiritual channels: real, verifiable scripture is read or faithfully paraphrased with exact book/chapter citations. No fabricated religious or historical stories, “secret proofs”, or false healing / wealth / miracle promises.
- [ ] Sensitive topics (war, crime/law, finance, health/psychology): neutral fact-checked reporting with 2-source verification. No medical, legal, or financial advice. No photorealistic AI avatars impersonating real experts, doctors, or lawyers. True-crime / mystery / survival: no gratuitous gore or sensationalized exploitation of victims.
- [ ] Weekly last-20 portfolio audit is current (titles + thumbnails + story skeletons + opening visuals). If the grid looked templated, repetitive, or mass-produced, uploads were paused or slowed and patterns refreshed before continuing.
- [ ] After drafting, the matching ZH or EN humanize specialist pass ran, then the Line-Out Test (劃線測試) passed: at least **30%** of the script remains unique to this channel’s persona, angle, breakdown, or proprietary framework. Synonym-swapped generic text does not pass.
- [ ] `script.json` records `channel_tier`, `aspect_ratio`, `language`, `blueprint`, `hook_type`, `opening_visual_rhythm`, `seeds`, `line_out_uniqueness_pct`, and `segments[]`.
- [ ] Pacing matches the tier: **A** slow/ambient, **B** 4–8s, **C** 2–4s. Shorts use Tier C and a standalone script.
- [ ] Shorts single-shot duration is at least **1.5–2.0 seconds**. No 0.4–0.8s micro-cuts.
- [ ] Shorts: 3-second hook scored on the 10-point rubric in `skills/specialists/shorts-hooks-and-muse-os/SKILL.md`. Winning hook is **≥ 6/10**. If all five candidates scored under 6, the topic angle was rewritten before voice.
- [ ] Every load-bearing number has a Claim Ledger line with **two independent sources** checked this session. Missing analytics stay unknown. Invented stats are forbidden. See `skills/specialists/documentary-and-whatif-explainer/SKILL.md`.
- [ ] Chinese narrated videos: scene timings locked to measured voiceover; captions split by natural clause, never mid-word or fixed-character chops. See `skills/specialists/chinese-audio-first-narration/SKILL.md`.

## Audio

- [ ] Narrative voiceover has natural emotion; not a flat read. Host persona and opening tone match the local IP Bible. No generic “AI assistant” read.
- [ ] Mix produced with `scripts/mix_audio.py` (ducking + two-pass loudnorm).
- [ ] Integrated loudness is between **−14 and −18 LUFS**.
- [ ] BGM is copyright-free. No original movie/trailer music.
- [ ] Original clip audio muted, except at most 1–2 punchline/meme moments of 2–3 seconds.
- [ ] Narration tails keep ≥ 0.3s; last line is not cut by `-shortest` or a fade-out.
- [ ] `scripts/mix_audio.py` was run with `--bed-out bgm_sfx_only.wav`. The archived stem is music + SFX only, with no narration.
- [ ] Pipeline stayed at $0. No paid dubbing SaaS, Sollo, Skool, or other paid promo tools.

## Picture

- [ ] Hybrid stack follows the 90/10 rule and the tier cadence. Generation stayed at zero spend (public `AI-` free-quota skill).
- [ ] Real scene art, custom illustration, or documentary imagery appears within the first 3 seconds. Opening is not more than 10 seconds of plain solid-color text-swap title cards.
- [ ] No stamped HUD/overlay across consecutive scenes (same corner badge, headline box, fake decorative chart, or bottom progress bar).
- [ ] Every chart, map, or timeline plots verified narration data and is styled for that beat. No fake decorative graphs.
- [ ] Every clip or generated scene depicts the person, place, object, era, or metaphor being narrated right then.
- [ ] Visuals rendered with the locked pipeline (`scripts/render_visuals.py`, `scripts/render_html_scene.py`, or the same equivalent path used for the 30s test).
- [ ] HTML/SVG/GSAP/Canvas scenes, when used, expose `seekToTime`/`render`, render at 30fps, and use 1920x1080 or 1080x1920. Scenes are restyled for the spoken beat. No identical HTML template stamped across consecutive scenes.
- [ ] Tier A Bible Sleep kept serene painterly / ambient visuals. Kinetic HTML explainers were not imported into sleep longs.
- [ ] Ken Burns uses 6x–8x supersampled `zoompan` or Pillow float-box `LANCZOS`. No raw-resolution `zoompan` and no integer `crop()` pan/zoom.
- [ ] Static / hold used when stillness beats motion.
- [ ] 30-second test clip and full video share the exact same rendering pipeline and visual style.
- [ ] No unintentional repeated clips. No official trailer loops. Copyrighted motion inserts stay 1–3 seconds.
- [ ] Callouts and source labels do not cover narration subtitles or chart numbers.
- [ ] No sudden framing or zoom jumps on the same still.

## Subtitles

- [ ] Tier A: burned-in subtitles skipped by default (`--skip-subtitles` on QA). Dual `.srt` tracks are still required when speech is present.
- [ ] Never burn stacked bilingual (Chinese + English together) hard-subs onto the video frame. Tier B/C and all Shorts: hard-burn ONLY the channel’s single primary language as clean single-line hard-subs (`zh-Hant` on Chinese channels, `en` on English channels). Tier A sleep skips hard-subs.
- [ ] Tier B/C: single-line ASS from `scripts/align_and_burn_subs.py`, `WrapStyle: 0`, never `WrapStyle: 2`.
- [ ] Subtitles burned **after** motion so text stays rock-steady.
- [ ] CJK ≤ 16 characters per line; Latin ≤ 42 (or equivalent width). No stacked bursts. No dual-language stacked hard-subs.
- [ ] Hard-burn via FFmpeg `ass=`. Bottom-center safe margins. Exact audio alignment. Zero missing lines.
- [ ] Shorts / 9:16: ASS margins overridden before burn-in (`MarginV` 672, `MarginR` 192, `MarginL` 64 on 1080×1920). Hard-sub sits above the YouTube Shorts title/description bar, left of the action rail, and clear of the CC overlay band. See `skills/specialists/shorts-safe-zone-and-export-qa/SKILL.md`.
- [ ] Primary-language `.srt` exported with `scripts/align_and_burn_subs.py --srt`.
- [ ] Chinese channels: clause-based splits still keep CJK ≤ 16 characters per line and 1:1 bilingual cue counts.
- [ ] Both `<slug>.zh-Hant.srt` and `<slug>.en.srt` exist, with natural idiomatic translation, exact 1:1 cue count, matching timestamps, zero empty cues, and zero missing lines.
- [ ] `scripts/check_bilingual_srt.py` returned **PASS** (exit 0).

## Four hard gates (all required)

- [ ] Gate 1: `scripts/full_video_qa.py` ran on the finished file from `0:00` to the end and returned **PASS** (exit 0), including `--zh-srt` and `--en-srt` when speech is present, plus `--channel-tier` matching `script.json`. Covers audio/video/subtitle sync, single-line hard-sub, zero repeated footage, zero jitter/flicker, visual variety / anti-template, and LUFS compliance.
- [ ] Jitter/flicker gate ran (default on): jumps/sec ≤ 3.0, detrended amplitude ≤ 0.6 px, non-cut luminance jump ≤ 3.0. Scene-cut MAD threshold 8.0.
- [ ] Visual-variety gate ran (default on). Tier A sleep / ambient used `--channel-tier A` so intentional holds stay warning-only. Proof frames checked for fake charts and unrelated stock.
- [ ] `report.json` / `report.md` include jitter, flicker, visual-variety, and bilingual SRT metrics.
- [ ] Start / mid / end proof frames inspected.
- [ ] Stickman channels: contact-sheet preview passed; every mentioned prop appeared on screen; frozen/black frame check found no accidental freeze or black gap. See `skills/specialists/stickman-and-2d-explainer/SKILL.md`.
- [ ] Gate 2: `scripts/check_bilingual_srt.py` returned **PASS**.
- [ ] Video uploaded **Unlisted** or **Private** to YouTube Studio. Raw file was never published before checks finished.
- [ ] Gate 3: YouTube Studio **Checks (Copyright)** shows **0 issues / no Content ID claims** and zero copyright restrictions.
- [ ] Gate 4: YouTube Studio → Subtitles (字幕) has **BOTH** Chinese (Traditional) `zh-Hant`/`zh-TW` and English `en` `.srt` tracks uploaded, for long-form and Shorts.
- [ ] Any failed gate was diagnosed with the exact failure/timestamp, root-caused, re-rendered or re-uploaded, and re-run until all 4 gates PASS.
- [ ] T-1 complete: fully produced, rendered, uploaded Unlisted/Private, and all 4 hard gates PASS the day before the target publish date.
- [ ] After all 4 gates PASS on T-1, visibility set to **Scheduled (`排程`)** for the channel’s target prime-time slot on the next day (T), with no wait for human or external manager approval. Immediate **Public** only when catching up a same-day slot that was explicitly requested.
- [ ] One-line chat confirmation posted:
  - `Scheduled Long (<YYYY-MM-DD HH:MM TZ>): <YouTube URL> — QA PASS (Copyright 0, ZH+EN CC)`
  - `Scheduled Short (<YYYY-MM-DD HH:MM TZ>): <YouTube URL> — QA PASS (Copyright 0, ZH+EN CC)`
  - Keep `Published Long:` / `Published Short:` only if published immediately.

## Packaging and schedule

- [ ] Thumbnail, title, description, and chapters follow `skills/06-packaging-and-upload/SKILL.md`. Thumbnail matches the IP Bible layout signature and locked palette, and uses one of the channel’s **2–3 rotated thumbnail compositions**. Knowledge channels may use the paper / editorial craft in `skills/specialists/knowledge-motion-and-paper-thumb/SKILL.md` without copying another channel’s art.
- [ ] If a turnkey pipeline was used, the v2.5 monetization wrapper still ran: unique IP Bible, 30% Line-Out Test, `full_video_qa.py`, and dual ZH/EN CC.
- [ ] Top-20 YouTube results for the main keyword inspected. Title avoids cloned formulas/clichés and uses a differentiated angle (mistake / why-not / hidden-cost / contrast, not a generic “How to”).
- [ ] Last 10 own-channel titles inspected. Title uses a rotated pattern from the bible’s 5–10 formats and does **not** reuse the same fill-in-the-blank formula with only a swapped noun or number. Title pattern code logged.
- [ ] Blueprint code `A/B/C/D`, hook type, opening visual rhythm, title pattern code, thumbnail composition code, and story skeleton logged in the channel-local `IP_BIBLE.md` ledger.
- [ ] Description includes a clear disclaimer whenever the video covers finance, legal/crime, or health/psychology.
- [ ] YouTube Studio **Altered or synthetic content** disclosure check completed. If the video contains realistic AI-generated visuals or realistic synthetic voices depicting real people/events/scenes that could be mistaken for real footage, the disclosure box is checked. Documentary, true-crime, historical, or business videos with photorealistic AI reenactments of real events or people explicitly evaluated the box and logged the decision reason. Stylized animations such as stick figures, pure text/data cards, or clearly stylized illustrations do not require over-checking.
- [ ] Channel region and upload language defaults set (English channels: United States + English (United States); Chinese channels: Traditional Chinese).
- [ ] Free YouTube Auto-Dubbing enabled for every language Studio currently offers for this video’s primary language. Review-before-publish left off or fast-checked. Localized titles/descriptions added for the top target markets.
- [ ] Subtitle rule unchanged: ONLY single primary-language hard-subs (Tier A Bible Sleep skips hard-subs) plus dual `zh-Hant` and `en` `.srt` CC tracks. No stacked bilingual hard-subs.
- [ ] Differentiated cadence kept (quality over a forced daily long). Sleep / ambient longs stay 3–4 days apart. Own 48–72h CTR and retention tracked in YouTube Studio Analytics. T-1 pre-produce plus next-day Scheduled (`排程`) prime-time slot kept.
- [ ] Publish safety valve respected: unresolved QA, bilingual SRT failure, missing CC track, Content ID, skipped title differentiation, failed last-10 title pattern check, missing blueprint or title-pattern log, missing required sensitive-topic disclaimer, or unchecked required disclosure means no Scheduled or Public publish.
- [ ] Rule 8: any Community Post (poll, behind-the-scenes topic teaser, scripture/question prompt), comment reply, or pinned comment used genuine channel material and real viewer comments only. No fake or fabricated comments.
- [ ] Rule 8 HARD GATE: every Community Post and comment reply was sent to the owner for explicit approval FIRST. Nothing was auto-posted or auto-replied publicly without the owner’s explicit go-ahead. Pinned comments MAY go live without waiting for owner approval.
- [ ] If 2 consecutive long videos underperformed, long-video uploads paused for 1 day or slowed to recovery cadence, Module 07 packaging audit run, packaging fixed, then cadence resumed.

## Creative experiment (only if Module 07 was used)

- [ ] Layer 1 held: skills `02`–`05` and `scripts/full_video_qa.py` unchanged in outcome (Content ID, jitter/flicker, single-line primary-language sync, dual ZH/EN CC tracks, no repeated footage, style lock, Unlisted/Private QA).
- [ ] Inspiration cites a same-niche high-performing pattern and a 2-line rationale. No invented gimmick.
- [ ] Exactly one new creative element versus the channel baseline.
- [ ] New visual style, effect, transition, or format passed a 30-second preview on the exact full-video pipeline.
- [ ] Experiment log started (hypothesis, source pattern, single change, 30s preview result). 48–72h CTR/AVD promote-or-rollback is scheduled after publish.
