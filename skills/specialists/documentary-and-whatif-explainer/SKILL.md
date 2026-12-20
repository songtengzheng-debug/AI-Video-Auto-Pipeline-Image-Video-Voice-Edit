# Specialist — Documentary and What-If Explainer (v3.1)

Load this module for **Business / Brand documentary long-form**, **Finance case studies**, and **What-If science explainers** (Shorts or long-form).

Core Skills `01`–`08` still run in order. This specialist adds a 9-stage documentary pipeline, a 7-act narrative outline, timestamped shot lists, chapter metadata, a 60-second What-If workflow, and a 2-independent-source Claim Ledger. It does **not** relax zero-jitter, single-line hard-subs, dual ZH/EN CC, or the four hard gates.

Upstream methods distilled here: documentary stage pipeline, What-If explainer Shorts, and truth-over-folklore creator-intelligence rules from the v2.7 source pack. This repository does not vendor those trees.

## Quality-floor overrides (read first)

| Incoming habit | Suite rule |
| --- | --- |
| Wait for a human to pick a topic or approve a stage | This suite proceeds on the assigned topic and self-schedules on T-1 after the four hard gates PASS. |
| Invent a missing view count, CTR, or “typical” stat | Unknown stays unknown. Never write `0` for a missing metric. Never invent analytics or load-bearing numbers. |
| Karaoke or stacked bilingual on-screen lines | Hard-burn **one** primary language. Dual language lives in the two `.srt` tracks. |
| One-source headline number | A load-bearing number needs **two independent sources** checked this session. |
| Copy a competitor’s documentary title | Top-20 differentiation still applies. |

## 9-stage documentary pipeline

Run these stages in order. A later stage may not start until the previous stage has a written artifact.

1. **Topic** — one subject, one promise. A hot-topic list is optional research, not a substitute for the assigned brief.
2. **Research** — collect only facts the later script can cite. Mark every unverified item as unverified.
3. **Outline** — write the 7-act outline below. Rotate Skill 08 blueprint `A/B/C/D` around this spine; do not freeze every episode on one act order.
4. **Script** — timestamped narration from the research file only. Aim for natural spoken pace. Do not pad with invented quotes or dates.
5. **Shotlist** — one row per shot, timed from the mixed voiceover, not from guessed offsets. Reuse the knowledge-motion shot-list fields when that specialist is also loaded.
6. **B-roll / picture** — cleared documents, verified charts, maps, recreations, programmatic HTML/SVG scenes from [`../../../scripts/render_html_scene.py`](../../../scripts/render_html_scene.py), and short muted inserts that depict the spoken person, place, object, era, or metaphor. Business Downfalls use verified revenue/stock charts. History beats use troop/route maps and timelines. No looping official trailers. No unrelated stock filler. No stamped HUD across cuts.
7. **Voiceover** — Skill 02 persona read. Mix with [`../../../scripts/mix_audio.py`](../../../scripts/mix_audio.py) and archive `bgm_sfx_only.wav`.
8. **Assemble** — picture lock, then Skill 04 subtitles. Preview and full video share one pipeline.
9. **Metadata** — title, description, chapters, thumbnail, dual CC, disclosure check. Skill 06 still owns packaging.

Resume from the failed stage. Do not rebuild a passed research file because a later render failed.

## 7-act narrative outline (Business / Brand / Finance long-form)

Use this spine inside the rotated Skill 08 blueprint. Timestamp each act against the mixed voiceover before picture build.

| Act | Job | Typical visual |
| --- | --- | --- |
| **1. Cold open** | Paradox, number, or unanswered question. No logo sting. Real scene art within 3 seconds. | Document crop, verified chart, reconstruction, or brand artifact |
| **2. Stakes** | Why this company, market, or decision matters now | Map, timeline, or comparison card |
| **3. Origin** | The first decision, filing, or constraint | Primary document or dated still |
| **4. Mechanism** | How the system actually worked | Process card, split-screen, or data brick |
| **5. Turn** | The counter-intuitive result or hidden cost | Before → after, or myth-bust card |
| **6. Climax / verdict** | The host’s evidenced conclusion | Locked palette, signature segment |
| **7. Aftermath** | What the viewer can do with it, plus source note | Landing card, no empty “future looks bright” wrap-up |

Chapter metadata: one chapter per act, titled in the channel primary language, starting at the act’s first spoken second. Skill 06 still writes the description.

Humanize the narration with [`../humanize-writing-zh-en/SKILL.md`](../humanize-writing-zh-en/SKILL.md) before the Line-Out Test. Chinese documentary channels also load [`../chinese-audio-first-narration/SKILL.md`](../chinese-audio-first-narration/SKILL.md).

## What-If 60-second science explainer

One question, one video. “What if the Earth stopped spinning?” is a video. “Space facts” is not.

The question must have a concrete, checkable answer with numbers. If the honest answer is “nobody knows”, pick another question. Prefer a visual payoff the viewer can see change. Never reuse a question the channel already answered.

### 3-hook scoring

Write three hooks, one of each kind:

1. **Number** — the biggest verified number first.
2. **Consequence** — what happens to a person standing there.
3. **Reversal** — the part everyone gets wrong.

Score each 0–2 on: understood with sound off, creates an open question, and every word is defensible in the Claim Ledger. Keep the highest. On a tie, keep the number hook. Speak the hook in the first 3 seconds and show on-screen text of seven words or fewer. No greeting, no channel name, no slow intro. Never promise what the video does not deliver.

When this Short also loads the Shorts hook specialist, the 5-candidate 10-point rubric still applies. The What-If 3-hook set is the science-specific shortlist; the 10-point score is the lock gate. A winning What-If hook still needs **≥ 6/10**.

### Script: one fact per scene

- 6–8 scenes, about 60 seconds.
- Scene 1 = chosen hook. Middle scenes: fact first, then one sentence of consequence. Last scene: the most memorable consequence, then a question to the viewer.
- Every scene adds a bigger number, a twist, a named place, or a timescale change. If a scene adds none, merge it or cut it.
- One idea per sentence. Measure each scene’s narration with `ffprobe`. Measured duration is the scene duration. If a scene runs long, cut words. Never speed up the voice to fit a guessed timeline.

## 2-independent-source Claim Ledger

No load-bearing number enters the script, the chart, the title, or the thumbnail without a ledger line:

| # | Claim as spoken | Value | Source 1 | Source 2 | Type |
| --- | --- | --- | --- | --- | --- |
| 1 | Example load-bearing figure | exact value | independent source A | independent source B | measured / model estimate / prediction |

Rules:

- Every load-bearing number needs **two independent sources** checked this session. One source may color background. It may not be the headline number.
- Type every claim: **measured**, **model estimate**, or **prediction**. Say the type in the narration when it matters. Never present a guess as a measured value.
- If sources disagree, speak the range or drop the number.
- Round for speech. Keep the exact value and both sources in the ledger.
- If a fact has no source, cut it. Check the source, not just the number.
- **Invented analytics, invented stats, and invented citations are forbidden.** A missing Studio metric stays unknown.

Deliver the ledger with the local production notes so later comments can be answered from the same sources. Do not paste private source URLs that identify a person into this public repository.

## Handoff

Pass the 7-act outline or What-If scene list, the timestamped shot list, the Claim Ledger, and the picture-locked MP4 to Skill 04. Log the blueprint, hook score, and ledger status in the channel-local IP Bible ledger.
