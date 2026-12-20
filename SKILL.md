# Master Orchestrator Skill (v3.1)

Single entry point for every YouTube production. Route **every** video — long-form and Shorts — strictly through the six production stages, apply Module 07 whenever craft would move beyond the starter template, and apply Module 08 on every video so the channel keeps a personal IP and stays outside YouTube’s Generic / Repetitive / Template-Mass-Produced Content trap.

v2.6 added a categorized specialist library under [`skills/specialists/`](./skills/specialists/). v2.7 expands that library to **8 focused modules**. v2.8 bans repetitive overlay templates and fake visuals, loosens cookie-cutter layout formulas, and sets a differentiated new-channel cadence. v2.9 adds the **T-1 Pre-Produce & YouTube Studio Scheduled Publishing** workflow: finish, upload Unlisted/Private, and pass all 4 hard QA gates the day before the target publish date, then schedule the prime-time slot. v3.0 adds **Channel-Wide YPP Monetization Compliance Guardrails** because YouTube evaluates the **entire channel**, not one video. v3.1 adds **free Multi-Language Audio Dubbing** and a **$0 Programmatic Code Animation Engine**. Specialists add craft. They never replace Core `01`–`08`.

## Channel Archetype → Exact Skill Extraction Table

Load skills in this order. Do not invent a parallel stack.

### Always Load (Core 01–08)

Every video, every channel:

1. [`skills/01-script-and-pacing/SKILL.md`](./skills/01-script-and-pacing/SKILL.md)
2. [`skills/02-voice-and-audio/SKILL.md`](./skills/02-voice-and-audio/SKILL.md)
3. [`skills/03-visual-and-editing/SKILL.md`](./skills/03-visual-and-editing/SKILL.md)
4. [`skills/04-subtitles-and-alignment/SKILL.md`](./skills/04-subtitles-and-alignment/SKILL.md)
5. [`skills/05-qa-and-copyright/SKILL.md`](./skills/05-qa-and-copyright/SKILL.md)
6. [`skills/06-packaging-and-upload/SKILL.md`](./skills/06-packaging-and-upload/SKILL.md)
7. [`skills/07-creative-evolution/SKILL.md`](./skills/07-creative-evolution/SKILL.md) — guarded creative evolution (cross-cutting)
8. [`skills/08-personal-ip-and-anti-template/SKILL.md`](./skills/08-personal-ip-and-anti-template/SKILL.md) — personal IP bible, modular anti-template rotation, monetization guardrails (cross-cutting)

Do not skip a production stage. Do not invent a parallel workflow. Modules 07 and 08 never replace stages `01`–`06`.

### Pick by Channel Archetype (Specialists)

| Channel archetype | Load these specialists | Notes |
| --- | --- | --- |
| **2D Stickman / Science Explainer (EN)** | [`stickman-and-2d-explainer`](./skills/specialists/stickman-and-2d-explainer/SKILL.md) + [`humanize-writing-zh-en`](./skills/specialists/humanize-writing-zh-en/SKILL.md) (**EN section**) + [`documentary-and-whatif-explainer`](./skills/specialists/documentary-and-whatif-explainer/SKILL.md) (**What-If + Claim Ledger**) | Shorts also load [`shorts-safe-zone-and-export-qa`](./skills/specialists/shorts-safe-zone-and-export-qa/SKILL.md) and [`shorts-hooks-and-muse-os`](./skills/specialists/shorts-hooks-and-muse-os/SKILL.md). Character reuse and GSAP/HTML motion still obey the v2.1 zero-jitter floor. |
| **Business / Brand Documentary (ZH/EN)** | [`documentary-and-whatif-explainer`](./skills/specialists/documentary-and-whatif-explainer/SKILL.md) (**7-Act Doc**) + [`knowledge-motion-and-paper-thumb`](./skills/specialists/knowledge-motion-and-paper-thumb/SKILL.md) + [`humanize-writing-zh-en`](./skills/specialists/humanize-writing-zh-en/SKILL.md) | Use the ZH or EN humanize section that matches the channel primary language. Chinese channels also load [`chinese-audio-first-narration`](./skills/specialists/chinese-audio-first-narration/SKILL.md). Shorts also load both Shorts specialists. |
| **Chinese Current Affairs / Knowledge & Anime/Movie Commentary** | [`chinese-audio-first-narration`](./skills/specialists/chinese-audio-first-narration/SKILL.md) + [`knowledge-motion-and-paper-thumb`](./skills/specialists/knowledge-motion-and-paper-thumb/SKILL.md) + [`humanize-writing-zh-en`](./skills/specialists/humanize-writing-zh-en/SKILL.md) (**ZH section**) | Shorts also load both Shorts specialists. Long-form still runs the 16:9 preflight. |
| **Sleep / Ambient Long-Form** | Core `01`–`08` + [`humanize-writing-zh-en`](./skills/specialists/humanize-writing-zh-en/SKILL.md) (**EN section**) | Skip fast-cut and Shorts specialists on Tier A long-form. Load both Shorts specialists only when making bedtime Shorts. |
| **New Turnkey Channel Setup** | [`turnkey-channel-pipelines`](./skills/specialists/turnkey-channel-pipelines/SKILL.md) + the matching niche specialists from the rows above | A turnkey kit may assemble. It must still inject IP Bible + 30% Line-Out Test + `full_video_qa.py` + dual ZH/EN CC. |

If a channel matches more than one row, load the union of those specialists. Core `01`–`08` still win on every conflict.

Each agent is its own strict QA gatekeeper and publisher. Run the full pipeline end-to-end without waiting for an external manager, supervisor bot, or human approval once the four hard gates pass on T-1, then schedule the next-day prime-time slot.

The suite is **1 Master Skill + 8 modular Core sub-skills + 8 specialist modules + 7 Python CLI scripts + 2 templates** ([`templates/IP_BIBLE.template.md`](./templates/IP_BIBLE.template.md) and [`templates/html_scene.template.html`](./templates/html_scene.template.html)). Each channel instantiates the IP Bible once in its own local workspace as `IP_BIBLE.md`.

## Iron Rule (No Regression)

Always `git pull` the latest `main` of this repository **at the start of every scheduled run and before starting any video**.

Never revert to legacy workflows, ad-hoc hardcoded timings, or unverified scripts.

This rule applies to **both Long-Form and Shorts**.

```bash
git pull --ff-only origin main
```

Read this file, then execute stages `01` → `06` in order. Consult Module 08 before stage `01` and again at packaging. Consult Module 07 before any creative experiment. Load the specialists for the channel archetype. Cross-check [`mistakes.md`](./mistakes.md), [`best-practices.md`](./best-practices.md), and [`qa-checklist.md`](./qa-checklist.md) before delivery.

## Autonomous Self-QA → Scheduled Publish Gate

Each agent acts as its own QA gatekeeper before publishing. Upload to YouTube Studio as **Unlisted** or **Private** first. Never publish a raw upload before checks finish.

Complete **all 4 mandatory hard gates**:

1. [`scripts/full_video_qa.py`](./scripts/full_video_qa.py) returns **PASS** (0:00–end audio/video/subtitle sync, single-line hard-sub, zero repeated footage, zero jitter/flicker, LUFS compliance).
2. [`scripts/check_bilingual_srt.py`](./scripts/check_bilingual_srt.py) returns **PASS** (1:1 cue count, timestamp alignment, natural `zh-Hant` and `en`).
3. YouTube Studio **Checks (Copyright)** shows **0 issues / no Content ID claims**.
4. YouTube Studio **Subtitles (字幕)** has **BOTH** Chinese (Traditional `zh-Hant`) and English (`en`) `.srt` tracks uploaded.

**If ANY gate fails:** do not publish or schedule. Diagnose the exact failure and timestamp, fix the root cause, re-render or re-upload, and re-run QA until **ALL 4 gates PASS**.

**Once ALL 4 gates PASS on T-1:** set YouTube Studio visibility to **Scheduled (`排程`)** for the channel’s target prime-time slot on the next day (T). Do not wait for human or external manager approval. Use immediate **Public** only when catching up a same-day slot that was explicitly requested.

v2.5 editorial and monetization gates in Module 08 must also be complete before Scheduled or Public: rotated blueprint logged, Top-20 title differentiation done, and the YouTube Studio Altered / Synthetic content disclosure check recorded.

v2.6 specialist gates sit beside those checks: humanize pass on the script, archetype visual craft, and Shorts safe-zone hard-sub placement when the export is 9:16.

v2.7 specialist gates sit beside those checks: Shorts 3-second hook score **≥ 6/10**, a 2-independent-source Claim Ledger for every load-bearing number, Chinese audio-first clause captions when that module is loaded, and Stickman Director v3.2 contact-sheet / prop-continuity checks when that module is loaded.

v2.8 visual gates sit beside those checks: no stamped HUD/overlay across consecutive scenes, no >10s solid-color text-swap opening, no fake decorative chart, and no semantically unrelated stock. Pass `--channel-tier` that matches `script.json` when running `full_video_qa.py`.

v2.9 delivery gates sit beside those checks: T-1 pre-produce, Unlisted/Private upload, all 4 hard gates PASS the day before the target publish date, then YouTube Studio **Scheduled (`排程`)** for the next-day prime-time slot.

v3.0 channel-wide YPP gates sit beside those checks: title-pattern rotation against the last 10 uploads, story-skeleton de-duplication against the last 20 videos, blueprint cap of at most 2 appearances in the last 4 videos, thumbnail composition rotation, 30-second promise payoff, scripture authenticity on Tier A sleep / spiritual channels, sensitive-topic disclaimers, the photorealistic AI reenactment disclosure decision with a logged reason, draft-only Community Posts and comment replies that wait for explicit owner approval, and pinned comments that MAY go live without waiting for owner approval.

v3.1 dubbing and picture gates sit beside those checks: free YouTube Auto-Dubbing enabled for every language Studio offers on that video, `bgm_sfx_only.wav` archived beside the master, localized titles/descriptions for the top target markets, and original HTML/SVG/GSAP or Canvas scenes rendered through [`scripts/render_html_scene.py`](./scripts/render_html_scene.py) whenever the beat needs programmatic picture craft. The four hard gates stay unchanged. The subtitle rule stays unchanged.

Right after scheduling, post this one-line confirmation in chat:

```text
Scheduled Long (<YYYY-MM-DD HH:MM TZ>): <YouTube URL> — QA PASS (Copyright 0, ZH+EN CC)
```

Use `Scheduled Short (<YYYY-MM-DD HH:MM TZ>):` for a Short.

Keep `Published Long:` / `Published Short:` only when the video was published immediately for an explicitly requested same-day catch-up:

```text
Published Long: <public YouTube URL> — QA PASS (Copyright 0, ZH+EN CC)
```

```text
Published Short: <public YouTube URL> — QA PASS (Copyright 0, ZH+EN CC)
```

The owner should receive only clean scheduled or published links.

## T-1 Pre-Produce & Scheduled Publishing Rule (v2.9)

Every long-form video and every Short follows this delivery path.

- **Pre-produce 1 day ahead (T-1):** Every long-form video and Short must be fully produced, rendered, uploaded to YouTube Studio as **Unlisted / Private**, and pass all 4 hard QA gates (`full_video_qa.py` PASS, `check_bilingual_srt.py` PASS, YouTube Studio Copyright = 0 issues, BOTH `zh-Hant` and `en` `.srt` CC tracks uploaded) **the day before its target publish date (T-1)**.
- **Schedule instead of raw instant publish:** Once all 4 hard gates PASS on T-1, set the video visibility in YouTube Studio to **Scheduled (`排程`)** for the channel’s target prime-time slot on the next day (T) so YouTube publishes automatically on time (with a clean 1-day buffer and zero last-minute rush or missed days). Only use immediate Public when catching up a same-day slot explicitly requested.
- **Updated one-line chat report format:**
  - `Scheduled Long (<YYYY-MM-DD HH:MM TZ>): <YouTube URL> — QA PASS (Copyright 0, ZH+EN CC)`
  - `Scheduled Short (<YYYY-MM-DD HH:MM TZ>): <YouTube URL> — QA PASS (Copyright 0, ZH+EN CC)`
  - Keep `Published Long:` / `Published Short:` only if published immediately.
- **Subtitle rule (explicit):** Never burn stacked bilingual (Chinese + English together) hard-subs onto the video frame. Burn ONLY the channel’s single primary language as clean single-line hard-subs (Tier A sleep skips hard-subs), and always upload BOTH `zh-Hant` and `en` `.srt` CC tracks in YouTube Studio so viewers in either language can toggle captions cleanly.

## v3.0 Channel-Wide YPP Monetization Compliance Guardrails

YouTube YPP review evaluates the **entire channel**, not one video. Apply these eight rules on every channel type. Keep every v2.9 rule intact: T-1 pre-produce, YouTube Studio Scheduled (`排程`) publish, single primary-language hard-sub, dual `zh-Hant` and `en` CC, 4 hard QA gates, zero copyright, and zero spend.

### Rule 1 — Own-Channel Title Pattern Rotation (5–10 Formats)

Every channel’s local `IP_BIBLE.md` must define **5–10 distinct title sentence patterns** and rotate them. Before publishing, check the channel’s last 10 uploaded titles. Never reuse the same fill-in-the-blank title formula with only a swapped noun or number. Keep the existing Top-20 competitor title differentiation. Log the title pattern code in the channel ledger.

### Rule 2 — Story-Skeleton De-Duplication

Record a 1-sentence story skeleton (`protagonist + conflict + resolution`) for every video and compare it against the channel’s last 20 videos. Reject and re-angle if it is merely the same story beat with a swapped location, brand, or historical figure. Tighten narrative blueprint rotation: any single blueprint (`A`/`B`/`C`/`D`) may appear **at most 2 times in the last 4 videos**, and never back-to-back. The v2.5 consecutive-video ban on repeating blueprint, hook type, or opening visual rhythm still applies.

### Rule 3 — Weekly Channel-Wide Portfolio Audit

Once a week, inspect the channel’s last 20 videos side-by-side (titles + thumbnails + story skeletons + opening visuals) as a YouTube YPP reviewer would. If the grid looks templated, repetitive, or mass-produced, pause or slow uploads and refresh patterns before continuing.

### Rule 4 — Thumbnail Layout Rotation (2–3 Compositions) + 30-Second Promise Payoff

Keep the channel’s brand colors and typography recognizable, but rotate **2–3 distinct thumbnail compositions** (the thumbnail disruptor) so the channel feed never looks like a stamped grid. Every claim or hook promised by the title and thumbnail must be genuinely addressed within the **first 30 seconds** and backed by real substance. Hard ban on sensationalized fear-mongering and unsatisfying or off-putting clickbait.

### Rule 5 — Scripture / Sleep / Spiritual Authenticity Rule (Tier A Sleep & Spiritual Channels)

Read or faithfully paraphrase real, verifiable scripture with exact book/chapter citations. Hard ban on fabricated religious or historical stories, “secret proofs”, or false promises (healing, wealth, miracles) in titles, thumbnails, or narration.

### Rule 6 — Sensitive Topics Guardrail (War, Crime/Law, Finance, Health/Psychology)

Maintain neutral, fact-checked reporting with 2-source verification. Never provide medical, legal, or financial advice. Add a clear disclaimer in the video description whenever covering finance, legal/crime, or health/psychology. Hard ban on photorealistic AI avatars impersonating real experts, doctors, or lawyers. For true-crime / mystery / survival, ban gratuitous gore and sensationalized exploitation of victims.

### Rule 7 — Photorealistic AI Reenactment Disclosure Check

Whenever documentary, true-crime, historical, or business videos include photorealistic AI reenactments of real events or people, explicitly evaluate and check YouTube Studio’s **Altered or Synthetic Content** disclosure box and log the decision reason in the local ledger.

### Rule 8 — Community Posts, Comment Replies, and Pinned Comments

Channels SHOULD prepare genuine YouTube Community Posts (社群貼文: polls, behind-the-scenes topic teasers, scripture/question prompts) and propose replies to real viewer comments (回覆觀眾訊息). Channels MAY pin comments (置頂留言) directly without waiting for owner approval. Never invent fake or fabricated comments. These actions keep authentic human engagement signals on the channel.

**HARD GATE:** Every Community Post and every reply to a viewer comment MUST be drafted and sent to the owner for explicit approval FIRST. NEVER auto-post a Community Post or auto-reply to viewers without the owner’s explicit go-ahead.

**Pinned comments:** Channels MAY pin comments directly. Pinning does not wait for owner approval.

## v3.1 Multi-Language Audio Dubbing

Keep the pipeline at **$0**. Use YouTube Studio’s free Auto-Dubbing plus free TTS. Paid dubbing SaaS, Sollo, Skool, and any other paid promo tool are forbidden.

### Free all-supported-languages standard

Every channel turns on YouTube Studio’s free built-in **Auto-Dubbing** for **every language Studio currently offers** for that video’s primary language. English primaries currently receive the widest set (including Spanish, Portuguese, Hindi, Japanese, Korean, German, French, Italian, Indonesian, Arabic, Polish, and other Studio-listed languages). Other primaries receive whatever Studio lists for that source language. Always confirm the live list on the video’s Languages page; do not invent a language Studio does not offer.

- Enable Auto-Dubbing in Studio Advanced settings if the channel does not already have it.
- Keep **Manually review dubs before publishing** off, or fast-check only, so dubs go live smoothly with the scheduled video.
- Set the video’s original language correctly. A wrong source language produces mistranslated dubs.
- Add localized titles and descriptions for the top target markets in Studio → Languages.
- Videos longer than 120 minutes, speech-free beds, or copyright-claimed masters may be ineligible. Dual `zh-Hant` + `en` CC still ships on those videos.

### Audio stem separation discipline

Always render and archive a clean `bgm_sfx_only.wav` (music + SFX without narration) alongside the final video:

```bash
python3 scripts/mix_audio.py \
  --narration narration.wav \
  --bgm bed.wav \
  --bed-out bgm_sfx_only.wav \
  --out mix.wav \
  --lufs -16
```

When a winning video later needs a custom foreign-language dub, mix the new narration onto that stem. Never dub over a finished mix that still contains the primary-language voice.

### Top-3 high-RPM free AI dub upgrade loop

For any video that outperforms the channel average, or that shows strong foreign-language watch time in YouTube Studio:

1. Pick the **top 2–3 highest-RPM / highest-watch-time foreign languages**.
2. Translate the locked script naturally into each language. Keep names, numbers, and claims faithful.
3. Generate a verified free TTS take with `edge-tts` or local `kokoro-tts`. Match persona and pacing. Reject a flat or rushed read.
4. Mix with [`scripts/mix_dub.py`](./scripts/mix_dub.py) onto `bgm_sfx_only.wav`. Use `--match-pacing` only inside the 0.90–1.10 window. If the take cannot fit, rewrite or re-TTS.
5. Listen for leftover primary-language vocal bleed, clipped tails, and duration drift.
6. In YouTube Studio → Languages, delete the automatic dub for that language if one exists, then upload the custom audio track. The file must be roughly the same length as the video.
7. Fast-check the published track. Keep the free auto-dubs on every other supported language.

### Subtitle rule (unchanged)

**ONLY** single primary-language hard-subs burned onto the video (Tier A Bible Sleep skips hard-subs) + dual `zh-Hant` and `en` `.srt` CC tracks uploaded in YouTube Studio. Never stacked bilingual hard-subs.

## v3.1 Free Programmatic Code Animation Engine

To make every channel’s visuals genuinely original at $0, **Programmatic Code Animation** is a first-class visual tool alongside custom illustrations.

- Write self-contained **HTML + CSS + SVG + GSAP / Canvas** scenes: animated timelines, interactive-looking maps, brand-downfall stock/revenue charts, historical troop/route maps, survival schematics, animated 2D stick-figure acting and expressions, and clean kinetic callouts.
- Render deterministically with [`scripts/render_html_scene.py`](./scripts/render_html_scene.py): headless Chromium / Playwright + FFmpeg, **30fps**, **1920x1080** long-form, **1080x1920** Shorts. Drive every frame from absolute time. Keep vector edges crisp, with zero flicker and zero jitter.
- Start from [`templates/html_scene.template.html`](./templates/html_scene.template.html), then restyle the scene for the spoken beat. Modular components may be reused. Identical repetitive templates may not.
- Charts, maps, and timelines still plot verified narration data only.

How each tier uses it:

| Channel / tier | Programmatic animation use |
| --- | --- |
| **Tier B Stickman / science explainer** | SVG stick-figure acting, expressions, props, and diagram pops |
| **Business Downfalls** | Verified stock/revenue charts, filing cards, before/after mechanism boards |
| **History Maps / Timelines** | Troop routes, dated maps, turning-point timelines |
| **Survival Schematics** | Step diagrams, kit layouts, process boards |
| **World Mysteries** | Place maps, evidence boards, kinetic callouts |
| **Tier A Bible Sleep** | Keep serene painterly / ambient visuals. Do not import kinetic HTML explainers into sleep longs |

Paid promo / SaaS animation or dubbing tools stay forbidden. Remotion remains optional and is not unrestricted MIT; prefer HTML/SVG + GSAP or the suite CLIs.

## Self-Scheduling and Built-In Safety Valve

Each agent maintains its own recurring production schedule and self-audit loop. Do not wait for external nudging.

- Always `git pull --ff-only origin main` at the start of every scheduled run so all agents stay synced.
- Pre-produce every long-form video and Short on T-1, then schedule the next-day prime-time slot in YouTube Studio.
- Track own recent YouTube Studio Analytics (48–72h CTR and retention).
- Keep a sustainable cadence the pipeline can QA. Quality beats a forced daily long. New channels use this differentiated guide:

| Channel format | Long-form cadence | Shorts cadence |
| --- | --- | --- |
| **Ultra-long Sleep / Ambient (3–4h)** | 1 long every 3–4 days (2/week) | 1 daily Short |
| **Deep Narrative / Historical Storytelling / True Mystery / Business Scandals (12–25m)** | 1 long every 2 days (3–4/week) | 1–2 daily standalone Shorts |
| **Fast Stick-Figure / Psychology Explainer (8–12m)** | 1 long every 1–2 days (4–5/week) | 2 daily standalone Shorts |

Do not force 1 long video per day across every genre. Ultra-long sleep uploads spaced 3–4 days apart avoid self-cannibalizing long-tail recommendations.

**Autonomous Safety Valve:** if 2 consecutive long videos underperform (near-zero impressions or very low CTR/retention), automatically pause long-video uploads for 1 day, or slow down to recovery cadence. Run a Module 07 Creative Evolution audit on thumbnails, titles, and hooks, fix packaging, then resume. See Skill 06 and Module 07.

## Two-Layer Creative Rule

- **Layer 1 — Immutable Quality Floor:** Skills `02`–`05` and `scripts/full_video_qa.py` stay locked. Zero Content ID claims, zero spend, zero background jitter/flicker, single-line synced primary-language hard-subs, dual `zh-Hant` + `en` YouTube CC tracks, zero unintentional repeated footage, preview-vs-full visual style lock, the v2.8 overlay / fake-chart / unrelated-stock bans, the Unlisted/Private self-QA gate, the v2.9 T-1 scheduled-publish path, the v3.0 channel-wide YPP guardrails, the v3.1 free Auto-Dubbing + stem archive rule, and the v3.1 programmatic animation anti-jitter floor. No experiment may violate Layer 1.
- **Layer 2 — Guarded Creative Evolution:** Agents may study high-performing videos in the same niche and adopt a better hook, structure, hybrid technique, or graphic **only** when the change raises viewer quality and passes all four Module 07 guardrails: evidence-based inspiration, one variable per experiment, a mandatory 30-second preview on the full-video pipeline, and a 48–72h CTR/AVD promote-or-rollback decision.

Module 08 sits beside both layers: the 20% IP fingerprint stays locked, the 80% narrative blueprints rotate, the four monetization guardrails stay mandatory, and the v3.0 channel-wide YPP rules stay mandatory. A Layer 2 experiment may not erase the fingerprint, skip the Pre-Script 3 Seeds, reuse the previous video’s blueprint, or ship a cloned title formula, recycled story skeleton, stamped thumbnail grid, or unpaid 30-second promise.

A specialist may add a storyboard method, a paper thumbnail layout, a GSAP rig, a 7-act documentary spine, or a 3-layer Shorts hook. It may not import karaoke captions, stacked bilingual hard-subs, looping gameplay plates, integer-pixel Ken Burns, a hardcoded API-key workflow, or a turnkey auto-upload that skips the four hard gates.

## Personal IP and Anti-Template Rule

Every channel keeps a local `IP_BIBLE.md` copied from [`templates/IP_BIBLE.template.md`](./templates/IP_BIBLE.template.md).

- **20% Fixed IP Fingerprint:** distinct host persona, stance, opening tone, and catchphrases; locked 2-primary + 1-accent palette; thumbnail layout signature; character/mascot consistency where used; 1-second sonic signature; one proprietary signature segment; and a living audience comment loop. Ban generic neutral “AI assistant” tone.
- **80% Modular Lego Rotation:** four interchangeable narrative blueprints (`A` Cold-Open Mystery / Reverse Chronology, `B` Head-to-Head Contrast / Versus, `C` Turning-Point Timeline Anatomy, `D` Myth-Busting / Hidden Mistake Breakdown) plus reusable visual bricks (data card, split-screen compare, map/timeline, primary clip/illustration).
- **No-Repeat Rotation Rule:** never use the same narrative blueprint, hook type, or opening visual rhythm on two consecutive videos. Any single blueprint (`A`/`B`/`C`/`D`) may appear **at most 2 times in the last 4 videos**. Log the blueprint code in the channel’s local ledger.
- **v3.0 channel-wide YPP rules:** rotate 5–10 title patterns, de-duplicate story skeletons against the last 20 videos, run the weekly last-20 portfolio audit, rotate 2–3 thumbnail compositions, pay off every title/thumbnail promise within the first 30 seconds, keep scripture authentic on Tier A sleep / spiritual channels, apply the sensitive-topics guardrail, log the photorealistic AI reenactment disclosure decision, draft Community Posts plus real-comment replies for owner approval before any public post, and pin comments directly when needed.

## Three Pacing Tiers by Channel Type

Pacing is **not** one-size-fits-all. Choose the tier from the channel type and lock it in `script.json` as `channel_tier`.

| Tier | Channel type | Typical length | Visual cadence | Defaults |
| --- | --- | --- | --- | --- |
| **A — Slow / Sleep & Ambient** | Sleep, ambient, long calm narration | 2–3h+ continuous | Low-brightness calm visuals; slow subtle motion or crossfades every tens of seconds / at chapter boundaries | **No** 2–3s rapid cuts. **No** distracting burned-in subtitles by default. |
| **B — Medium / Business, Finance & Educational Explainer** | Explainers, finance, education | 8–25 min | Meaningful visual progression every **4–8 seconds** | Genre-true pictures: reconstructions, maps, verified charts, documents, comparisons, callouts. Clarity and logic first. A chart appears only for verified spoken data. |
| **C — Fast / Commentary, Recaps & All Shorts** | Commentary, recaps, **every Short** | Shorts ≤ 60s; recaps vary | Visual change every **2–4 seconds** | Freeze-frames with callout boxes, short muted clips, side-by-side comparisons, progressive infographics, or stick-figure staging. Shorts single-shot minimum **1.5–2.0 seconds**. |

Shorts always use **Tier C**, even if the parent channel is Tier A or Tier B.

A Module 07 experiment may refine craft inside the locked tier. It may not import Tier C rapid cuts into Tier A, or leave a Tier C Short on a static frame.

## v2.8 Hard Ban — Repetitive Overlays and Fake Visuals

These four rules are forbidden on every video:

- **FORBIDDEN:** Stamping one fixed overlay/HUD frame (same corner badge, same headline box, same fake decorative chart, same bottom progress bar) across consecutive scenes.
- **FORBIDDEN:** Opening with more than 10 seconds of plain solid-color text-swap slides or title cards. Open with real visual storytelling, custom scene art, or documentary imagery within the first 3 seconds.
- **FORBIDDEN:** Fake or decorative charts/graphs that do not plot real verified data from the narration. Show a chart, map, or timeline only when visualizing actual facts, and style it fresh for that beat.
- **FORBIDDEN:** Semantically unrelated generic stock clips. Every visual clip or generated scene must directly depict the person, place, object, era, or metaphor being narrated right then.

## Creative Freedom — Less Rigid Formula, Better Craft

Each creator or agent invents visual storytelling for the genre: cinematic historical art, documentary scene reconstructions, custom maps and diagrams, hand-drawn stick-figure humor, or peaceful slow ambient nature for sleep. Do not ship cookie-cutter slides.

Keep only the true non-negotiable guardrails:

- zero copyright infringement
- zero spend (pair generation with the public `AI-` free-quota skill)
- smooth anti-flicker motion
- expressive narrative voiceover
- bilingual `zh-Hant` + `en` CC `.srt` tracks
- self-QA before publishing

## Anti-Flicker & Anti-Jitter Standard

- Prefer a `static` / `hold` clip over jittery motion.
- Never run raw-resolution FFmpeg `zoompan` or integer `crop()` for slow pan/zoom. Use `scripts/render_visuals.py`: 6x–8x supersampled `zoompan` (default 8x) or Pillow float-box `LANCZOS` resize.
- HTML/SVG/GSAP specialists must drive motion from float transforms and absolute time. Integer-pixel snaps still fail QA.
- Burn subtitles **after** motion so text stays rock-steady.
- Shorts single-shot minimum duration is **1.5–2.0 seconds**. Avoid 0.4–0.8s micro-cuts and sudden framing/zoom jumps on the same image.
- Full-length QA fails on background jitter or brightness flicker. See Skill 05.

## Mandatory pipeline

### 01 — Script and pacing
Write a standalone script. Shorts are never lazily clipped from a long video. Before drafting, confirm the local `IP_BIBLE.md`, pick a rotated blueprint `A/B/C/D` that respects the last-4 cap, write the Pre-Script 3 Non-Generic Seeds, and write the 1-sentence story skeleton. Compare that skeleton against the channel’s last 20 videos and re-angle if it is the same beat with a swapped location, brand, or historical figure. After drafting, run the matching humanize specialist section, then pass the Line-Out Test (劃線測試 ≥ 30% uniqueness). Confirm every title/thumbnail promise is paid off within the first 30 seconds. On Tier A sleep / spiritual channels, cite real scripture with book/chapter. On war, crime/law, finance, or health/psychology topics, keep 2-source verification and never give medical, legal, or financial advice. Emit canonical `script.json` with `channel_tier`, `aspect_ratio`, `language`, `blueprint`, and `segments[]`. If the hook or structure is an experiment, open a Module 07 log first. Do not start voice generation until Module 08 script gates pass.

### 02 — Voice and audio
Generate expressive narrative voiceover (`edge-tts` or `kokoro-tts`) in the locked host persona, never a generic AI-assistant read. Mix with strictly copyright-free BGM via [`scripts/mix_audio.py`](./scripts/mix_audio.py). Target **−14 to −18 LUFS**. Auto-duck BGM under narration. Mute original clip audio by default. Keep the channel’s 1-second sonic signature copyright-free. Always pass `--bed-out bgm_sfx_only.wav` and archive that stem with the master.

### 03 — Visuals and editing
Build the hybrid visual stack with the **90/10 rule** and a strict **Visual Style Lock**. Use the IP Bible palette, thumbnail signature, and modular visual bricks inside the chosen blueprint. Invent genre-true pictures. Do not stamp one overlay template across cuts. Render with [`scripts/render_visuals.py`](./scripts/render_visuals.py), or with [`scripts/render_html_scene.py`](./scripts/render_html_scene.py) for HTML/SVG/GSAP/Canvas scenes that still obey the anti-jitter standard. Any 30-second test clip must use the exact same pipeline and visual style as the full video. Follow the Anti-Flicker & Anti-Jitter Standard and the v2.8 hard bans. A new visual style, effect, transition, or format must pass the Module 07 30-second preview gate before a full-length render. Pair generation with the public `AI-` free-quota skill so the pipeline stays at zero spend.

### 04 — Subtitles and alignment
Align words with `faster-whisper` (or WhisperX) and write single-line ASS via [`scripts/align_and_burn_subs.py`](./scripts/align_and_burn_subs.py). Use `WrapStyle: 0`. Never use `WrapStyle: 2`. Never burn stacked bilingual (Chinese + English together) hard-subs onto the video frame. For Tier B and Tier C, including all Shorts, hard-burn ONLY the channel’s single **primary language** as clean single-line hard-subs after picture motion is locked: Traditional Chinese `zh-Hant` on Chinese channels, English `en` on English channels. Tier A sleep skips hard-subs by default. Always upload BOTH `zh-Hant` and `en` `.srt` CC tracks in YouTube Studio so viewers in either language can toggle captions cleanly.

Every Short and every 9:16 export must then apply the Shorts safe-zone ASS override in [`skills/specialists/shorts-safe-zone-and-export-qa/SKILL.md`](./skills/specialists/shorts-safe-zone-and-export-qa/SKILL.md) before burn-in. The default 9:16 `MarginV = 72` collides with the YouTube Shorts title/description bar.

Every long-form video and every Short with speech must also keep two timestamp-synced CC files: `<slug>.zh-Hant.srt` and `<slug>.en.srt`. Export the primary track with `--srt`, translate cue-for-cue without changing timestamps, and keep exact 1:1 cue counts. See Skill 04.

### 05 — QA and copyright
Run [`scripts/full_video_qa.py`](./scripts/full_video_qa.py) from `0:00` to the end, including the default jitter/flicker gate, the visual-variety / anti-template check, `--channel-tier`, and the bilingual SRT flags `--zh-srt` / `--en-srt`. Run [`scripts/check_bilingual_srt.py`](./scripts/check_bilingual_srt.py) as its own PASS gate. Then upload **Unlisted** or **Private** to YouTube Studio and confirm Checks (Copyright) shows 0 issues / no Content ID claims before publishing. See Skill 05 for the four hard gates and the fail-fix-rerun loop. Shorts also need the safe-zone contact-sheet check from the specialist module.

### 06 — Packaging and upload
Apply thumbnail, title, description, chapters, region/language defaults, cadence, and the safety valve in the packaging skill. Knowledge channels may use the paper / editorial thumbnail craft in the knowledge specialist, still inside the IP Bible signature. Rotate one of the channel’s 2–3 thumbnail compositions. Before locking a title, inspect the top ~20 YouTube results for the main keyword, differentiate the angle, and check the channel’s last 10 uploaded titles so the same fill-in-the-blank formula is not reused with only a swapped noun or number. Log the blueprint code and title pattern code in the local ledger. Add a description disclaimer whenever covering finance, legal/crime, or health/psychology. On upload, complete the YouTube Studio **Altered or synthetic content** disclosure check, including photorealistic AI reenactments of real events or people, and log the decision reason. In YouTube Studio → Subtitles (字幕), upload **both** Chinese (Traditional) and English `.srt` tracks for long-form videos and Shorts. Turn on free Auto-Dubbing for every language Studio offers, keep review-before-publish off or fast-checked, and add localized titles/descriptions for the top target markets. Finish this stage on T-1. After all 4 hard gates PASS, set visibility to **Scheduled (`排程`)** for the next-day prime-time slot and post the one-line scheduled-link confirmation. Use immediate **Public** only for an explicitly requested same-day catch-up. If preparing a Community Post or comment reply, draft it and wait for the owner’s explicit approval before any public action. Pinned comments MAY be posted directly without waiting for owner approval. After publish, run the Top-3 high-RPM dub upgrade loop when a video outperforms or shows strong foreign watch time.

### 07 — Creative evolution
Consult Module 07 before any hook, structure, visual, effect, or format experiment. After an approved experiment is published, wait 48–72 hours, compare CTR and AVD/retention to the channel baseline, then promote a clear win into the playbook or roll back to the proven baseline. If 2 consecutive long videos underperform, run the Module 07 packaging audit from the safety valve. See Module 07 for the experiment log.

### 08 — Personal IP and anti-template
Consult Module 08 on every video. Keep the 20% fingerprint locked, rotate the 80% blueprint under the last-4 cap, write the 3 seeds, pass the 30% Line-Out Test, rotate the title pattern against the last 10 uploads, de-duplicate the story skeleton against the last 20 videos, differentiate the title against the Top-20 results, log `A/B/C/D` and the title pattern code locally, complete the Altered / Synthetic disclosure check with a logged reason, keep the weekly last-20 portfolio audit current, keep Community Posts plus real-comment replies draft-only until the owner approves, and pin comments directly when needed. See Module 08 and [`templates/IP_BIBLE.template.md`](./templates/IP_BIBLE.template.md).

## Runnable CLI

```bash
pip install -r scripts/requirements.txt
python3 -m playwright install chromium

python3 scripts/mix_audio.py --narration narration.wav --bgm bgm.wav --bed-out bgm_sfx_only.wav --out mix.wav --lufs -16
python3 scripts/mix_dub.py --narration dub.es.wav --bed bgm_sfx_only.wav --out mix.es.wav --match-pacing --lufs -16
python3 scripts/render_visuals.py kenburns --image still.jpg --out kb.mp4 --duration 4 --aspect 16:9
python3 scripts/render_visuals.py static --image still.jpg --out hold.mp4 --duration 2 --aspect 16:9
python3 scripts/render_html_scene.py --html templates/html_scene.template.html --out scene.mp4 --duration 4 --aspect 16:9
python3 scripts/align_and_burn_subs.py --from-cues cues.json --video silent.mp4 --ass subs.ass --srt my-video.en.srt --out burned.mp4 --language en
python3 scripts/check_bilingual_srt.py --zh-srt my-video.zh-Hant.srt --en-srt my-video.en.srt
python3 scripts/full_video_qa.py --video final.mp4 --out qa-out --language en --channel-tier B --zh-srt my-video.zh-Hant.srt --en-srt my-video.en.srt
```

For Shorts, generate ASS first, apply the safe-zone margin override, then burn with `--burn-only`.

## Delivery floor

- Latest `main` pulled at the start of every scheduled run; no legacy workflow.
- Local `IP_BIBLE.md` instantiated; 20% fingerprint locked; 5–10 title patterns and 2–3 thumbnail compositions defined; blueprint `A/B/C/D` rotated, capped at 2 appearances in the last 4 videos, and logged; Pre-Script 3 Seeds written; story skeleton recorded and checked against the last 20 videos; Line-Out Test ≥ 30%.
- Matching specialists loaded for the channel archetype; humanize pass completed before voice.
- Shorts 3-second hook scored ≥ 6/10; if every candidate scored under 6, the topic angle was rewritten.
- Every load-bearing number has a 2-independent-source Claim Ledger line. No invented analytics or stats.
- Correct pacing tier for the channel type.
- Differentiated cadence: quality over a forced daily long; sleep longs stay 3–4 days apart.
- No stamped HUD/overlay across consecutive scenes; real scene art within the first 3 seconds; no >10s solid-color text-swap opening.
- Charts, maps, and timelines plot verified narration data only; every clip matches the spoken person, place, object, era, or metaphor.
- Zero-jitter motion or a static hold; primary-language subtitles burned after motion.
- Zero spend: generation paired with the public `AI-` free-quota skill. No paid promo/SaaS tools (Sollo, Skool, paid dubbing SaaS).
- Free YouTube Auto-Dubbing enabled for every language Studio offers on that video; review-before-publish off or fast-checked; localized titles/descriptions for the top target markets.
- Clean `bgm_sfx_only.wav` archived beside the master. Winning videos upgrade the top 2–3 foreign languages with a free TTS dub mixed onto that stem.
- Programmatic HTML/SVG/GSAP/Canvas scenes, when used, rendered at 30fps through `scripts/render_html_scene.py` and restyled for the spoken beat. Tier A Bible Sleep keeps painterly / ambient visuals.
- Shorts hard-subs sit inside the 9:16 safe box (bottom 672 px, right 192 px, top 288 px, left 48 px on 1080×1920).
- Dual `zh-Hant` + `en` `.srt` tracks with 1:1 cue timing; both uploaded in YouTube Studio. Never stacked bilingual hard-subs; burn only the single primary language as clean single-line hard-subs (Tier A sleep skips hard-subs).
- Copyright-safe picture and music; original clip audio muted by default.
- Preview and full video share one rendering pipeline.
- All 4 hard gates PASS: `full_video_qa.py`, `check_bilingual_srt.py`, Studio Checks (Copyright) at 0 issues, and both ZH+EN CC tracks uploaded.
- Top-20 title differentiation done; last-10 own-channel title pattern check done; title pattern code logged; thumbnail composition rotated; title and thumbnail promises paid off within the first 30 seconds; YouTube Studio Altered / Synthetic content disclosure check recorded with the decision reason.
- Tier A sleep / spiritual videos cite real scripture with book/chapter and make no false healing, wealth, or miracle promises.
- Sensitive topics use 2-source verification, never give medical/legal/financial advice, carry a description disclaimer when required, and never use photorealistic AI avatars impersonating real experts, doctors, or lawyers.
- Weekly last-20 portfolio audit is current; if the grid looks templated, uploads pause or slow until patterns are refreshed.
- Community Posts and comment replies, when prepared, are drafts only. They use real viewer comments, never fabricated quotes, and they wait for the owner’s explicit go-ahead before any public post or reply. Pinned comments MAY go live without waiting for owner approval.
- T-1 pre-produce: fully produced, rendered, uploaded Unlisted/Private, and all 4 hard gates PASS the day before the target publish date.
- After gates PASS on T-1, YouTube Studio **Scheduled (`排程`)** for the next-day prime-time slot; immediate Public only for an explicitly requested same-day catch-up; one-line scheduled-link (or published-link) confirmation posted.
- Own schedule, 48–72h analytics, and the 2-consecutive-underperform safety valve kept current.
- Any creative experiment passed Module 07: one variable, approved 30-second preview, Layer 1 intact.
- Turnkey kits, when used, still carry the v2.5 monetization wrapper.
- No personal names, emails, channel handles, or machine-local paths written into this repository.

## Upstream Attribution & Open-Source Reference

v2.6 distills techniques from these free public skills. This repository does not vendor their source trees. Re-read each upstream license before copying code.

| Slug | Upstream |
| --- | --- |
| stickman-2d | https://github.com/i-amraj/free_stick_man_video_skill |
| explainer-director | https://github.com/mdhassan91/explainer-director |
| html-explainer | https://github.com/lucasnotfound59/html-explainer-video |
| vibe-knowledge | https://github.com/xiazhuo123456789/vibe-knowledge-video |
| ctrl-h-paper-thumb | https://github.com/heshamadel1/ctrl-h |
| motion-film | https://github.com/Praduan-1510/motion-film |
| video-director | https://github.com/aakashH242/video-director |
| humanizer-zh | https://github.com/Hyacehila/humanizer-zh-next |
| humanizer-en | https://github.com/nudarofficial/humanize |
| muse-video-production | https://github.com/ShadowByteEG/Roshi-Skills |
| yt-long-automation | https://github.com/asjadfar/youtube-long-video-automation |
| yt-shorts-automation | https://github.com/asjadfar/youtube-shorts-automation |
| reddit-shorts-automation | https://github.com/NewGamer62/reddit-shorts-automation |
| tiny-paradox-tv | https://github.com/Ballistic99/TinyParadoxTV |
| reel-studio | https://github.com/tofuurem/reel-studio-skill |
| faceless-creator-free | https://github.com/afraimhossainruman/faceless-creator-kit-free |
| motion-preflight-qa | https://github.com/Shk2005/motion-preflight-qa |
| storyboard-director | https://github.com/jiazehe0818/director-skills |

v2.7 distills craft from these free specialist skills. Slugs only; no source trees, license wrappers, or key-handling steps are copied into this repository.

| Slug | Used by |
| --- | --- |
| muse-youtube-shorts-faceless-channel-operating-system | `shorts-hooks-and-muse-os` |
| 3-second-hook-check-free-9-16-shorts-hook-qa | `shorts-hooks-and-muse-os` |
| youtube-documentary-video-maker-from-one-prompt | `documentary-and-whatif-explainer` |
| what-if-explainer-shorts | `documentary-and-whatif-explainer` |
| youtube-creator-intelligence-scripts-hooks-analytics | `documentary-and-whatif-explainer` |
| video-fast | `chinese-audio-first-narration` |
| anime-content-automation-skills | `chinese-audio-first-narration` |
| ai-video-animator-stickman-director | `stickman-and-2d-explainer` |
| stickman-outlier-video-pipeline-turn-viral-shorts-patterns | `stickman-and-2d-explainer` |
| stickman-shorts-3d-ai-video-maker | craft notes only; API-key-in-HTML workflow omitted |
| ai-shorts-reels-starter-engine-free | Shorts hook / prosody overlap; suite floor wins |
| faceless-youtube-channel-automation | turnkey overlap; suite wrapper wins |
