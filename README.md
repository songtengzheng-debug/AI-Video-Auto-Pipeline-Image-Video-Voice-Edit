# YouTube Production Skill Suite (v3.1)

Modular, executable production system for long-form videos and Shorts.

> Last updated: 2026-12-20 (v3.1)

## Iron Rule (No Regression)

Always `git pull` the latest `main` **at the start of every scheduled run and before starting any video**. Never revert to legacy workflows, ad-hoc hardcoded timings, or unverified scripts. This applies to **both Long-Form and Shorts**.

```bash
git pull --ff-only origin main
```

Then start at [`SKILL.md`](./SKILL.md). That master orchestrator routes every production through `skills/01-*` → `skills/06-*`, through [`skills/07-creative-evolution/SKILL.md`](./skills/07-creative-evolution/SKILL.md) whenever craft would move beyond the starter template, and through [`skills/08-personal-ip-and-anti-template/SKILL.md`](./skills/08-personal-ip-and-anti-template/SKILL.md) on every video. v3.1 then loads the matching specialists from [`skills/specialists/`](./skills/specialists/), applies the channel-wide YPP compliance guardrails, turns on free YouTube Auto-Dubbing, and uses programmatic HTML/SVG animation wherever the beat needs original picture craft.

The suite is **1 Master Skill + 8 Modular Core Sub-Skills + 8 Specialist Modules + 7 CLI Scripts + 2 templates** ([`templates/IP_BIBLE.template.md`](./templates/IP_BIBLE.template.md) and [`templates/html_scene.template.html`](./templates/html_scene.template.html)). Each agent runs end-to-end as its own QA gatekeeper and publisher. Each channel instantiates the IP Bible once in its own local workspace.

## Channel routing (read this first)

Always load Core `01`–`08`. Then pick specialists by archetype:

| Channel archetype | Specialists |
| --- | --- |
| 2D Stickman / Science Explainer (EN) | `stickman-and-2d-explainer` + `humanize-writing-zh-en` (EN) + `documentary-and-whatif-explainer` (What-If + Claim Ledger); Shorts also load `shorts-safe-zone-and-export-qa` + `shorts-hooks-and-muse-os` |
| Business / Brand Documentary (ZH/EN) | `documentary-and-whatif-explainer` (7-Act Doc) + `knowledge-motion-and-paper-thumb` + `humanize-writing-zh-en`; ZH also loads `chinese-audio-first-narration`; Shorts also load both Shorts specialists |
| Chinese Current Affairs / Knowledge & Anime/Movie Commentary | `chinese-audio-first-narration` + `knowledge-motion-and-paper-thumb` + `humanize-writing-zh-en` (ZH); Shorts also load both Shorts specialists |
| Sleep / Ambient Long-Form | Core `01`–`08` + `humanize-writing-zh-en` (EN); skip fast-cut / Shorts specialists unless making bedtime Shorts |
| New Turnkey Channel Setup | `turnkey-channel-pipelines` + the matching niche specialists |

The full extraction table lives near the top of [`SKILL.md`](./SKILL.md).

## What changed in v3.1

v3.1 keeps the v3.0 YPP rules, with Rule 8 now allowing pinned comments without owner approval, plus the T-1 scheduled-publish path, the four hard QA gates, zero copyright, and zero spend. It adds two production upgrades that stay inside the free stack.

- **Multi-Language Audio Dubbing (free all-supported-languages standard + Top-3 high-RPM upgrade loop).** Every channel turns on YouTube Studio’s free built-in Auto-Dubbing for every language Studio currently offers for that video’s primary language. Keep **review before publish** off, or fast-check only, so dubs go live with the video. Add localized titles and descriptions for the top target markets. Always archive a clean `bgm_sfx_only.wav` (music + SFX, no narration) beside the final video via [`scripts/mix_audio.py --bed-out`](./scripts/mix_audio.py). When a video beats the channel average, or Studio shows strong foreign-language watch time, replace YouTube’s automatic dub on the **top 2–3 highest-RPM / highest-watch-time foreign languages** with a verified, pacing-matched free TTS dub (`edge-tts` or local `kokoro-tts`) mixed onto that stem with [`scripts/mix_dub.py`](./scripts/mix_dub.py) and uploaded in YouTube Studio → Languages / Audio tracks. If an auto-dub already exists for that language, delete it first, then upload the custom track.
- **Subtitle rule unchanged.** Burn ONLY the channel’s single primary language as clean single-line hard-subs (Tier A Bible Sleep skips hard-subs). Always upload BOTH `zh-Hant` and `en` `.srt` CC tracks in YouTube Studio. Never burn stacked bilingual hard-subs.
- **Free Programmatic Code Animation Engine.** Original HTML + CSS + SVG + GSAP / Canvas scenes are now a first-class visual tool beside custom illustrations. Render them deterministically with [`scripts/render_html_scene.py`](./scripts/render_html_scene.py) (headless Chromium / Playwright + FFmpeg, 30fps, `1920x1080` long-form, `1080x1920` Shorts). Start from [`templates/html_scene.template.html`](./templates/html_scene.template.html) and restyle every scene for the spoken beat. Tier B Stickman, Business Downfalls, History Maps/Timelines, Survival Schematics, and World Mysteries use this engine heavily. Tier A Bible Sleep keeps serene painterly / ambient visuals.
- **$0 stack only.** Paid promo / SaaS tools are forbidden, including Sollo, Skool, and paid dubbing SaaS. Voice stays on `edge-tts` or `kokoro-tts`. Picture stays on the suite CLIs, HTML/SVG, and cleared free libraries.
- **Rule 8 pinned comments (置頂留言).** Channels MAY pin comments directly without waiting for owner approval. Replies to viewer comments (回覆觀眾訊息) and YouTube Community Posts (社群貼文) stay strictly draft-only pending explicit owner approval.

## What changed in v3.0

YouTube YPP review evaluates the **entire channel**, not one video. v3.0 adds **Channel-Wide YPP Monetization Compliance Guardrails** across every channel type. All v2.9 rules stay in force: T-1 pre-produce, YouTube Studio Scheduled (`排程`) publish, single primary-language hard-sub, dual `zh-Hant` and `en` CC, 4 hard QA gates, zero copyright, and zero spend.

- **Rule 1 — Own-Channel Title Pattern Rotation (5–10 Formats).** Every channel’s local `IP_BIBLE.md` defines **5–10 distinct title sentence patterns** and rotates them. Before publishing, check the channel’s last 10 uploaded titles. Never reuse the same fill-in-the-blank title formula with only a swapped noun or number. Top-20 competitor title differentiation stays mandatory. Log the title pattern code in the channel ledger.
- **Rule 2 — Story-Skeleton De-Duplication.** Record a 1-sentence story skeleton (`protagonist + conflict + resolution`) for every video and compare it against the channel’s last 20 videos. Reject and re-angle if it is merely the same story beat with a swapped location, brand, or historical figure. Narrative blueprint rotation tightens: any single blueprint (`A`/`B`/`C`/`D`) may appear **at most 2 times in the last 4 videos**, and never back-to-back.
- **Rule 3 — Weekly Channel-Wide Portfolio Audit.** Once a week, inspect the channel’s last 20 videos side-by-side (titles + thumbnails + story skeletons + opening visuals) as a YouTube YPP reviewer would. If the grid looks templated, repetitive, or mass-produced, pause or slow uploads and refresh patterns before continuing.
- **Rule 4 — Thumbnail Layout Rotation (2–3 Compositions) + 30-Second Promise Payoff.** Keep the channel’s brand colors and typography recognizable, but rotate **2–3 distinct thumbnail compositions** so the channel feed never looks like a stamped grid. Every claim or hook promised by the title and thumbnail must be genuinely addressed within the **first 30 seconds** and backed by real substance. Hard ban on sensationalized fear-mongering and unsatisfying or off-putting clickbait.
- **Rule 5 — Scripture / Sleep / Spiritual Authenticity Rule (Tier A Sleep & Spiritual Channels).** Read or faithfully paraphrase real, verifiable scripture with exact book/chapter citations. Hard ban on fabricated religious or historical stories, “secret proofs”, or false promises (healing, wealth, miracles) in titles, thumbnails, or narration.
- **Rule 6 — Sensitive Topics Guardrail (War, Crime/Law, Finance, Health/Psychology).** Maintain neutral, fact-checked reporting with 2-source verification. Never provide medical, legal, or financial advice. Add a clear disclaimer in the video description whenever covering finance, legal/crime, or health/psychology. Hard ban on photorealistic AI avatars impersonating real experts, doctors, or lawyers. For true-crime / mystery / survival, ban gratuitous gore and sensationalized exploitation of victims.
- **Rule 7 — Photorealistic AI Reenactment Disclosure Check.** Whenever documentary, true-crime, historical, or business videos include photorealistic AI reenactments of real events or people, explicitly evaluate and check YouTube Studio’s **Altered or Synthetic Content** disclosure box and log the decision reason in the local ledger.
- **Rule 8 — Community Posts, Comment Replies, and Pinned Comments.** Channels SHOULD prepare genuine YouTube Community Posts (polls, behind-the-scenes topic teasers, scripture/question prompts) and propose replies for real viewer comments. Never invent fake or fabricated comments. **Pinned comments (置頂留言):** channels MAY pin comments directly without waiting for owner approval. **HARD GATE:** every Community Post (社群貼文) and every reply to a viewer comment (回覆觀眾訊息) MUST be drafted and sent to the owner for explicit approval FIRST. NEVER auto-post a Community Post or auto-reply to viewers without the owner’s explicit go-ahead.

## What changed in v2.9

- **T-1 Pre-Produce & Scheduled Publishing Rule.** Every long-form video and Short must be fully produced, rendered, uploaded to YouTube Studio as **Unlisted / Private**, and pass all 4 hard QA gates (`full_video_qa.py` PASS, `check_bilingual_srt.py` PASS, YouTube Studio Copyright = 0 issues, BOTH `zh-Hant` and `en` `.srt` CC tracks uploaded) **the day before its target publish date (T-1)**.
- Once all 4 hard gates PASS on T-1, set visibility in YouTube Studio to **Scheduled (`排程`)** for the channel’s target prime-time slot on the next day (T) so YouTube publishes automatically on time, with a clean 1-day buffer and zero last-minute rush or missed days. Immediate **Public** is only for catching up a same-day slot that was explicitly requested.
- One-line chat report after scheduling:
  - `Scheduled Long (<YYYY-MM-DD HH:MM TZ>): <YouTube URL> — QA PASS (Copyright 0, ZH+EN CC)`
  - `Scheduled Short (<YYYY-MM-DD HH:MM TZ>): <YouTube URL> — QA PASS (Copyright 0, ZH+EN CC)`
  - Keep `Published Long:` / `Published Short:` only if published immediately.
- Subtitle rule restated: never burn stacked bilingual (Chinese + English together) hard-subs onto the video frame. Burn ONLY the channel’s single primary language as clean single-line hard-subs (Tier A sleep skips hard-subs), and always upload BOTH `zh-Hant` and `en` `.srt` CC tracks in YouTube Studio so viewers in either language can toggle captions cleanly.

## What changed in v2.8

- Hard ban on repetitive overlay templates and fake visuals. Do not stamp one HUD frame (same corner badge, same headline box, same fake decorative chart, same bottom progress bar) across consecutive scenes. Do not open with more than 10 seconds of plain solid-color text-swap title cards. Real visual storytelling, custom scene art, or documentary imagery must appear within the first 3 seconds.
- Charts, maps, and timelines appear only when they plot real verified data from the narration, and they are styled fresh for that beat. Every clip or generated scene must depict the person, place, object, era, or metaphor being spoken right then.
- Creative freedom mandate: loosen cookie-cutter layout formulas so each genre can invent its own craft — cinematic historical art, documentary reconstructions, custom maps and diagrams, hand-drawn stick-figure humor, or peaceful slow ambient nature for sleep. Non-negotiable guardrails stay: zero copyright infringement, zero spend (pair with the public `AI-` free-quota skill), smooth anti-flicker motion, expressive narrative voiceover, bilingual `zh-Hant` + `en` CC `.srt` tracks, and self-QA before publishing.
- Differentiated new-channel cadence. Quality beats a forced daily long. Ultra-long sleep / ambient (3–4h): 1 long every 3–4 days (2/week) + 1 daily Short. Deep narrative / historical / true mystery / business scandals (12–25m): 1 long every 2 days (3–4/week) + 1–2 daily standalone Shorts. Fast stick-figure / psychology explainer (8–12m): 1 long every 1–2 days (4–5/week) + 2 daily standalone Shorts.
- [`scripts/full_video_qa.py`](./scripts/full_video_qa.py) keeps the previous CLI and adds a visual-variety / anti-template check. It flags long solid-color openings, excessive consecutive nearly-identical static frames, and persistent corner or bottom overlays. Pass `--channel-tier A` for sleep / ambient so intentional holds stay warning-only. `--skip-visual-variety` disables the new check.

## What changed in v2.7

- Expanded the specialist library from 5 modules to **8**. New modules: [`shorts-hooks-and-muse-os`](./skills/specialists/shorts-hooks-and-muse-os/SKILL.md), [`documentary-and-whatif-explainer`](./skills/specialists/documentary-and-whatif-explainer/SKILL.md), and [`chinese-audio-first-narration`](./skills/specialists/chinese-audio-first-narration/SKILL.md).
- Shorts now classify Reach Mode vs Monetization Mode, write a 3-layer hook, score five candidates on a 10-point rubric (lock at **≥ 6/10**; if all five score under 6, fix the topic angle), design one of four loop types, and diagnose post-publish VVSA plus retention-curve shape.
- Business / Brand / Finance long-form can run a 9-stage documentary pipeline and a 7-act outline with timestamped shot lists and chapter metadata. What-If science explainers keep one fact per scene and a **2-independent-source Claim Ledger**. Invented analytics and stats are forbidden.
- Chinese narrated channels lock scene timings to measured voiceover, drive TTS and captions from one script, split captions by natural clause, and run a pronunciation/duration preflight. Commentary and anime theory can use a 9-beat retention arc.
- Stickman channels gain Director v3.2 craft: centered shot-reverse-shot framing, prop continuity, mood BGM + diegetic SFX + a pre-punchline beat of silence, a contact-sheet preview gate, and a frozen/black frame check. Outlier mining compares small-channel hits with flops on the same channel and extracts structure without copying.
- Master `SKILL.md` routing now maps all 8 specialists. Core `01`–`08`, the five CLIs, and the IP Bible template stay unchanged. v2.5 quality floors remain mandatory.
- Insecure API-key-in-file or API-key-in-HTML workflows are omitted. Voice stays on Skill 02 (`edge-tts` or `kokoro-tts`).

## What changed in v2.6

- Added a categorized specialist library under `skills/specialists/` so agents can extract craft without mixing channel types.
- Five focused modules: ZH/EN humanize writing, stickman and 2D explainer, knowledge motion and paper thumbnail, Shorts safe-zone and export QA, and turnkey channel pipelines.
- Master `SKILL.md` now opens with a Channel Archetype → Exact Skill Extraction Table. Core `01`–`08` stay mandatory and unchanged in order.
- Distilled 18 free upstream skills into non-conflicting checklists. Third-party karaoke captions, stacked bilingual hard-subs, looping gameplay plates, integer-pixel motion, and approval-wait upload flows lose to the v2.5 quality floor.
- Shorts hard-subs must clear YouTube’s title/description bar, right-side action rail, and CC overlay. On `1080x1920` the cautious box is top 288 px, bottom 672 px, left 48 px, right 192 px. Agents override the default 9:16 `MarginV = 72` before burn-in.
- Turnkey pipelines may speed assembly only when they still inject a unique IP Bible, the 30% Line-Out Test, `full_video_qa.py`, and dual ZH/EN CC.
- Upstream attribution lists the exact public GitHub URLs of all 18 integrated free skills.

## What changed in v2.5

- Added Module 08: Personal IP Bible, Modular Anti-Template Rotation, and YouTube Monetization Guardrails.
- Core architecture: **20% Fixed IP Core + 80% Modular Lego Rotation**. The fingerprint (persona, stance, palette, thumbnail signature, sonic signature, proprietary segment, comment loop) stays locked. Four narrative blueprints (`A/B/C/D`) rotate so consecutive videos never share the same blueprint, hook type, or opening visual rhythm.
- Four hard monetization guardrails against Generic / Repetitive / Template-Mass-Produced Content: Pre-Script 3 Non-Generic Seeds, Script Line-Out Test (劃線測試 ≥ 30% uniqueness), Top-20 competitor title differentiation, and the YouTube Studio Altered / Synthetic content disclosure check.
- New copy-ready [`templates/IP_BIBLE.template.md`](./templates/IP_BIBLE.template.md). Each channel fills a local `IP_BIBLE.md` and keeps the per-video blueprint ledger there. Filled bibles stay out of this public repository.
- Skill 01 now blocks voice generation until the seeds, line-out test, and blueprint rotation pass. Skill 06 and `qa-checklist.md` now require Top-20 title differentiation, blueprint logging, and the disclosure check.

## What changed in v2.4

- Autonomous Self-QA & Self-Publish Mode: every video-production agent runs 100% independently from script through Public publish.
- Upload to YouTube Studio as **Unlisted** or **Private** first. Never publish a raw file before checks finish.
- Four mandatory hard gates before Public: `scripts/full_video_qa.py` PASS, `scripts/check_bilingual_srt.py` PASS, YouTube Studio Checks (Copyright) at 0 issues / no Content ID claims, and both Chinese (Traditional `zh-Hant`) and English (`en`) `.srt` tracks uploaded.
- If any gate fails: do not publish; diagnose the exact failure and timestamp, fix the root cause, re-render or re-upload, and re-run QA until all 4 gates pass.
- Once all 4 gates PASS, the agent immediately switches visibility to **Public** with no wait for human or external manager approval.
- After Public, post a one-line chat confirmation with the public YouTube URL, video type (Long / Short), and `QA PASS (Copyright 0, ZH+EN CC)`.
- Each agent keeps its own recurring schedule (cadence per channel tier), pulls this repo at the start of every scheduled run, and tracks 48–72h CTR and retention.
- Autonomous safety valve: if 2 consecutive long videos underperform, pause long-video uploads for 1 day or slow to recovery cadence, run a Module 07 audit on thumbnails/titles/hooks, fix packaging, then resume.

## What changed in v2.3

- Bilingual Chinese + English subtitle standard for every channel, long-form video, and Short.
- Hard-burn only the channel primary language: Traditional Chinese `zh-Hant` on Chinese channels, English `en` on English channels. Existing single-line hard-sub rules stay in force. Tier A still skips burned-in subtitles by default.
- Every video with speech keeps two timestamp-synced CC files: `<slug>.zh-Hant.srt` and `<slug>.en.srt`, with exact 1:1 cue counts, matching timestamps, and natural idiomatic translation.
- `scripts/align_and_burn_subs.py --srt` exports the aligned primary-language SubRip file alongside ASS burn-in.
- Zero-extra-dependency bilingual SRT QA in `scripts/check_bilingual_srt.py`, also invoked by `scripts/full_video_qa.py --zh-srt` / `--en-srt` or `--bilingual-srt`.
- YouTube Studio → Subtitles (字幕) must receive **both** Chinese (Traditional) and English tracks before publishing long-form videos or Shorts. Dual CC keeps the primary language on screen, lets viewers toggle the secondary language, improves bilingual search indexing, and prepares 1:1 files for future Multi-Language Audio (多音軌).

## What changed in v2.2

- Added Module 07: Creative Evolution & Safe Experimentation, with a Two-Layer Architecture.
- Layer 1 locks the quality floor in skills `02`–`05` and `scripts/full_video_qa.py`: zero Content ID claims, zero jitter/flicker, single-line synced subtitles, zero unintentional repeated footage, preview-vs-full style lock, and the Private-upload QA gate.
- Layer 2 lets producers study high-performing niche patterns and adopt improvements only when they raise viewer quality and pass four guardrails: evidence-based inspiration, a single-variable experiment, a mandatory 30-second preview on the full-video pipeline, and a 48–72h CTR/AVD promote-or-rollback decision.
- Experiment log template plus good/bad examples for Tier A, Tier B, and Tier C.

## What changed in v2.1

- Zero-jitter Ken Burns: default 8x lanczos-supersampled `zoompan`, then lanczos downscale. Optional `--engine pillow` uses float-box `LANCZOS` resize. Raw-resolution `zoompan` and integer `crop()` are forbidden for slow pan/zoom.
- `static` / `hold` mode for rock-steady still clips when stillness beats motion.
- Automated background jitter and brightness-flicker QA in `scripts/full_video_qa.py`.
- Anti-Flicker & Anti-Jitter Standard: burn subtitles after motion, keep Shorts shots at least 1.5–2.0 seconds, prefer a static hold over jittery motion.

## What changed in v2.0

- Master orchestrator plus six modular production sub-skills.
- Three pacing tiers by channel type (sleep/ambient, explainer, commentary/Shorts). The old one-size-fits-all “change every 2–3 seconds” rule is retired.
- Four tested CLI scripts under `scripts/` for mix, visuals, subtitles, and full-length QA.
- Single-line ASS burn-in with `WrapStyle: 0` (never `WrapStyle: 2`).
- Mandatory Private YouTube Studio upload with zero Content ID claims before publishing.

## File map

| Path | Role |
| --- | --- |
| [`SKILL.md`](./SKILL.md) | Master orchestrator, archetype routing table, iron rule, self-QA / T-1 scheduled-publish gate |
| [`skills/01-script-and-pacing/SKILL.md`](./skills/01-script-and-pacing/SKILL.md) | Script schema, hook, pacing tiers, seeds, line-out test, blueprint rotation |
| [`skills/02-voice-and-audio/SKILL.md`](./skills/02-voice-and-audio/SKILL.md) | Voiceover, BGM, loudness, ducking, `bgm_sfx_only.wav` stem archive, Top-3 free TTS dub mix |
| [`skills/03-visual-and-editing/SKILL.md`](./skills/03-visual-and-editing/SKILL.md) | Hybrid visuals, 90/10 rule, style lock, anti-jitter motion, v2.8 overlay / fake-chart / stock bans, v3.1 HTML/SVG/GSAP programmatic animation |
| [`skills/04-subtitles-and-alignment/SKILL.md`](./skills/04-subtitles-and-alignment/SKILL.md) | Word alignment, primary-language ASS burn-in, dual ZH/EN `.srt` |
| [`skills/05-qa-and-copyright/SKILL.md`](./skills/05-qa-and-copyright/SKILL.md) | Full-length QA, bilingual SRT gate, Unlisted/Private copyright check, four hard gates, v3.0 30-second payoff / sensitive-topic / scripture / AI-reenactment checks |
| [`skills/06-packaging-and-upload/SKILL.md`](./skills/06-packaging-and-upload/SKILL.md) | Thumbnail composition rotation, metadata, dual CC upload, free Auto-Dubbing, localized titles/descriptions, title-pattern rotation, Top-20 differentiation, disclosure check, sensitive-topic disclaimer, T-1 scheduled publish, differentiated cadence, safety valve |
| [`skills/07-creative-evolution/SKILL.md`](./skills/07-creative-evolution/SKILL.md) | Two-layer creative evolution, four guardrails, experiment log, underperformance audit |
| [`skills/08-personal-ip-and-anti-template/SKILL.md`](./skills/08-personal-ip-and-anti-template/SKILL.md) | Personal IP fingerprint, A/B/C/D rotation, four monetization guardrails, v3.0 channel-wide YPP compliance rules |
| [`skills/specialists/humanize-writing-zh-en/SKILL.md`](./skills/specialists/humanize-writing-zh-en/SKILL.md) | ZH/EN anti-cliché polish beside Skill 01 and the 30% Line-Out Test |
| [`skills/specialists/stickman-and-2d-explainer/SKILL.md`](./skills/specialists/stickman-and-2d-explainer/SKILL.md) | FK/SVG stickman reuse, Director v3.2 framing/audio, outlier mining, smooth programmatic motion |
| [`skills/specialists/knowledge-motion-and-paper-thumb/SKILL.md`](./skills/specialists/knowledge-motion-and-paper-thumb/SKILL.md) | Storyboard shot lists, density checks, data cards, paper/editorial thumbnails |
| [`skills/specialists/shorts-safe-zone-and-export-qa/SKILL.md`](./skills/specialists/shorts-safe-zone-and-export-qa/SKILL.md) | 9:16 safe-zone margins, Shorts hard-sub placement, export preflight |
| [`skills/specialists/shorts-hooks-and-muse-os/SKILL.md`](./skills/specialists/shorts-hooks-and-muse-os/SKILL.md) | Reach vs Monetization, 3-layer hook, 10-point score, loops, VVSA diagnosis, Related Video bridge |
| [`skills/specialists/documentary-and-whatif-explainer/SKILL.md`](./skills/specialists/documentary-and-whatif-explainer/SKILL.md) | 9-stage / 7-act documentary pipeline, What-If 60s workflow, 2-source Claim Ledger |
| [`skills/specialists/chinese-audio-first-narration/SKILL.md`](./skills/specialists/chinese-audio-first-narration/SKILL.md) | Audio-first ZH timeline, clause captions, pronunciation preflight, 9-beat commentary arc |
| [`skills/specialists/turnkey-channel-pipelines/SKILL.md`](./skills/specialists/turnkey-channel-pipelines/SKILL.md) | Turnkey pipeline comparison plus the mandatory monetization wrapper |
| [`templates/IP_BIBLE.template.md`](./templates/IP_BIBLE.template.md) | Copy-ready channel IP Bible, title-pattern library, thumbnail compositions, story-skeleton ledger, weekly portfolio audit |
| [`templates/html_scene.template.html`](./templates/html_scene.template.html) | Self-contained HTML/SVG starter scene with a deterministic `seekToTime` clock |
| [`scripts/`](./scripts/) | Runnable Python CLIs (`mix_audio`, `mix_dub`, `render_visuals`, `render_html_scene`, `align_and_burn_subs`, `full_video_qa`, `check_bilingual_srt`) |
| [`docs/verified-open-source-engines.md`](./docs/verified-open-source-engines.md) | 2026 engine and license reference, including Playwright HTML capture and free GSAP |
| [`mistakes.md`](./mistakes.md) | Failure modes that must not recur |
| [`best-practices.md`](./best-practices.md) | Current production standards |
| [`qa-checklist.md`](./qa-checklist.md) | Hard delivery gate, including T-1 scheduled publishing, v3.0 channel-wide YPP checks, v3.1 dubbing, and programmatic animation |

## Upstream attribution

v2.6 distills techniques from these free public repositories. This suite does not vendor their source trees.

- https://github.com/i-amraj/free_stick_man_video_skill
- https://github.com/mdhassan91/explainer-director
- https://github.com/lucasnotfound59/html-explainer-video
- https://github.com/xiazhuo123456789/vibe-knowledge-video
- https://github.com/heshamadel1/ctrl-h
- https://github.com/Praduan-1510/motion-film
- https://github.com/aakashH242/video-director
- https://github.com/Hyacehila/humanizer-zh-next
- https://github.com/nudarofficial/humanize
- https://github.com/ShadowByteEG/Roshi-Skills
- https://github.com/asjadfar/youtube-long-video-automation
- https://github.com/asjadfar/youtube-shorts-automation
- https://github.com/NewGamer62/reddit-shorts-automation
- https://github.com/Ballistic99/TinyParadoxTV
- https://github.com/tofuurem/reel-studio-skill
- https://github.com/afraimhossainruman/faceless-creator-kit-free
- https://github.com/Shk2005/motion-preflight-qa
- https://github.com/jiazehe0818/director-skills

v2.7 distills craft from these free specialist skills (slugs only; no source trees or key-handling steps copied):

- muse-youtube-shorts-faceless-channel-operating-system
- 3-second-hook-check-free-9-16-shorts-hook-qa
- youtube-documentary-video-maker-from-one-prompt
- what-if-explainer-shorts
- youtube-creator-intelligence-scripts-hooks-analytics
- video-fast
- anime-content-automation-skills
- ai-video-animator-stickman-director
- stickman-outlier-video-pipeline-turn-viral-shorts-patterns
- stickman-shorts-3d-ai-video-maker (craft notes only; API-key workflow omitted)
- ai-shorts-reels-starter-engine-free
- faceless-youtube-channel-automation

## Quick start

```bash
pip install -r scripts/requirements.txt
python3 -m playwright install chromium
python3 scripts/mix_audio.py --help
python3 scripts/mix_dub.py --help
python3 scripts/render_visuals.py --help
python3 scripts/render_html_scene.py --help
python3 scripts/align_and_burn_subs.py --help
python3 scripts/full_video_qa.py --help
python3 scripts/check_bilingual_srt.py --help
```

FFmpeg and ffprobe must be on `PATH`. HTML scene renders also need Playwright Chromium.

Copy [`templates/IP_BIBLE.template.md`](./templates/IP_BIBLE.template.md) into the channel workspace as `IP_BIBLE.md` before the next script. Copy [`templates/html_scene.template.html`](./templates/html_scene.template.html) when a beat needs an original programmatic scene, then restyle it for that beat.

## Privacy

This is a public repository. Keep every file generic: no real person names, emails, channel handles or URLs, account nicknames, or local machine paths.
