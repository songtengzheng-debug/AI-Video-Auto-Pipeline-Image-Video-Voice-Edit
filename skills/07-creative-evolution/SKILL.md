# 07 — Creative Evolution & Safe Experimentation (v3.1)

Cross-cutting skill. Use it whenever a producer wants to evolve craft, style, structure, or effects beyond the starter template in stages `01`–`06`.

Stages `01`–`06` still run in order on every video. This module never replaces them. It decides **whether** a creative change is allowed, **how** to test it, and **whether** to keep it.

Rotating the four Module 08 narrative blueprints is the default playbook, not an experiment. A Layer 2 change may not erase the 20% IP fingerprint, skip the Pre-Script 3 Seeds, or reuse the previous video’s blueprint. See [`../08-personal-ip-and-anti-template/SKILL.md`](../08-personal-ip-and-anti-template/SKILL.md).

## Two-Layer Architecture

Creative work is split into two layers. Layer 2 may move. Layer 1 never moves.

| Layer | Name | Status |
| --- | --- | --- |
| **1** | Immutable Quality Floor | Never negotiable. No experiment may violate it. |
| **2** | Guarded Creative Evolution | Allowed only when the change raises viewer quality **and** passes all four guardrails. |

If a proposed idea conflicts with Layer 1, reject it. Do not “make an exception for this one video.”

---

## Layer 1 — Immutable Quality Floor (Never Negotiable)

Everything in [`../02-voice-and-audio/SKILL.md`](../02-voice-and-audio/SKILL.md) through [`../05-qa-and-copyright/SKILL.md`](../05-qa-and-copyright/SKILL.md), plus [`../../scripts/full_video_qa.py`](../../scripts/full_video_qa.py), stays locked.

A creative experiment is forbidden if it would cause any of the following:

| Floor | Locked requirement |
| --- | --- |
| Copyright | Zero Content ID claims and zero copyright restrictions after the Unlisted/Private upload check. |
| Motion | Zero background jitter and zero brightness flicker. Ken Burns stays on the supersampled / Pillow float-box path, HTML/SVG scenes stay on the absolute-time `scripts/render_html_scene.py` path, or the shot is a static hold. |
| Subtitles | Single-line, speech-synced primary-language hard-subs. ASS `WrapStyle: 0`. Burn after picture motion is locked. Dual `zh-Hant` + `en` `.srt` tracks stay 1:1 and both upload to YouTube Studio. Tier A still skips burned-in subtitles by default. |
| Footage | Zero unintentional repeated footage. Copyrighted motion inserts stay 1–3 seconds. Every clip depicts the spoken person, place, object, era, or metaphor. |
| Visual honesty | No stamped HUD/overlay across consecutive scenes. No >10s solid-color text-swap opening. Charts plot verified narration data only. |
| Style lock | The 30-second preview and the full video use the exact same rendering pipeline and visual style. Style lock does not require the same overlay on every cut. |
| QA gate | All 4 hard gates PASS on T-1 before Scheduled or Public: `scripts/full_video_qa.py` from `0:00` to the end, `scripts/check_bilingual_srt.py`, YouTube Studio Checks (Copyright) at 0 issues, and both `zh-Hant` + `en` CC tracks uploaded. Upload stays Unlisted or Private until those gates pass. |

Also keep the rest of the production floor: copyright-free BGM, original clip audio muted by default, loudness −14 to −18 LUFS, tier pacing, and Shorts single-shot minimum 1.5–2.0 seconds.

Layer 1 is the quality contract. Layer 2 is how the channel gets better without breaking that contract.

---

## Layer 2 — Guarded Creative Evolution (How to Innovate Safely)

Producers **should** study recent high-performing, high-retention videos in the **same niche** and look for craft that the starter template does not yet cover:

- new hooks and first-30-second structures
- pacing structures that hold attention without breaking the tier
- hybrid clip techniques
- visual effects, motion graphics, and infographics
- storytelling formats

Propose or adopt an improvement **only when** it genuinely raises viewer quality and passes all four guardrails below. The starter template is the baseline, not a ceiling. Random novelty is not evolution.

Describe inspiration as a **pattern** (shot type, timing, graphic, narrative beat). Keep this public repository free of channel names, handles, video URLs, and personal identifiers. Record the observed pattern, the niche, and why it retained viewers.

### Guardrail 1 — Evidence-Based Inspiration Only

Cite a concrete pattern observed in recent high-performing or high-retention videos in the same niche. Do not invent random gimmicky effects or visual clutter.

Before adding anything, write a **2-line rationale**:

1. What viewer pain point or retention drop the change solves.
2. Which observed pattern addresses that drop, and why it fits this tier.

If the rationale cannot be written in two lines, the idea is not ready.

### Guardrail 2 — Single-Variable Experiment

Introduce **at most one** new creative element per video or experiment so the result is attributable.

Allowed: one new hook shape, **or** one new chart treatment, **or** one new transition, **or** one new callout style.

Forbidden: overhauling hook, pacing, graphics, music, and thumbnail in the same upload.

Hold every other variable at the channel’s current baseline.

### Guardrail 3 — Mandatory 30-Second Preview Gate

Any new visual style, effect, transition, or format **must** first be rendered as a **30-second test clip** on the exact full-video pipeline:

- same `scripts/render_visuals.py` or `scripts/render_html_scene.py` path (or the same locked equivalent)
- same aspect ratio, tier cadence, subtitle rules, and anti-jitter standard
- same audio mix rules when the clip includes sound

Review the clip before spending quota on a full-length render.

Reject immediately if the clip looks awkward, noisy, off-tone, jittery, cluttered, or unlike the rest of the channel. A failed preview never proceeds to a full render “to see it in context.”

The approved 30-second clip and the later full video must still obey the Visual Style Lock in Skill 03.

### Guardrail 4 — 48–72h Data-Driven Promote or Rollback

After an approved experiment is published, wait **48–72 hours**, then compare:

- click-through rate (CTR)
- average view duration (AVD) and retention curve

against the channel’s recent baseline (same format, same tier, recent uploads).

| Outcome | Decision |
| --- | --- |
| Retention and/or CTR **clearly improve**, and Layer 1 still holds | **Promote** the technique into the channel’s standard playbook. Propose adding the proven technique to this shared repository so other channels can reuse it. |
| Performance drops, retention falls at the new beat, or viewers react poorly | **Rollback** cleanly to the proven baseline on the next upload. Do not keep a losing experiment “to give it more time” past the 72-hour window unless the sample is too small to judge; if the sample is too small, mark the log `inconclusive` and do not promote. |
| Mixed or noisy result | Keep the baseline. Do not promote. Optionally re-test the **same single variable** later with a cleaner setup. |

Promotion into this repository still requires a generic write-up: pattern, tier, rationale, preview result, and 48–72h outcome. No channel identifiers.

---

## Experiment Log Template

Copy this block for every experiment. One log per video.

```text
Experiment ID:
Date:
Channel tier: A | B | C
Format: long-form | Short

Hypothesis:
  (one sentence: if we add X, then CTR or AVD/retention should improve because Y)

Source Inspiration:
  Niche:
  Observed pattern (no channel names, handles, or URLs):
  Why that pattern retained viewers:

2-line rationale:
  1. Viewer pain point or retention drop:
  2. Why this single change addresses it:

Single Change:
  (exactly one creative element; list what stays at baseline)

Layer 1 check:
  Content ID / jitter-flicker / single-line sync / no repeated footage / style lock / Unlisted-Private QA: pass | fail

30s Preview Result:
  Pipeline matched full video: yes | no
  Look: clean | awkward | noisy | off-tone
  Decision: approve full render | reject

48–72h CTR / AVD Outcome:
  Baseline CTR / AVD:
  Experiment CTR / AVD:
  Retention note (where the curve moved):

Promote / Rollback Decision:
  promote | rollback | inconclusive
  Playbook update:
  Shared-repo proposal (only if promoted):
```

Do not start a second experiment until the current log has a preview decision. Do not promote until the 48–72h fields are filled.

---

## Good vs bad experiments

### Tier A — Sleep / ambient

**Good.** Recent high-retention sleep videos in the niche hold a quiet still for tens of seconds, then use one slow crossfade at the chapter boundary, with a low-brightness chapter card.

- Pain point: listeners drop when a hard cut or bright title card breaks the sleep state.
- Single change: add that one chapter-boundary crossfade + dim card. Keep hold/Ken Burns, loudness, and “no burned-in subtitles” unchanged.
- Preview: 30 seconds spanning one chapter join, same pipeline as the full render.
- Promote only if 48–72h AVD holds or rises and comments do not report jarring cuts.

**Bad.** Add 2–3 second rapid cuts, particle overlays, bouncing lyrics, or karaoke subtitles “to keep people watching.” That violates Tier A pacing, the subtitle default, and Guardrail 1.

### Tier B — Explainer / business

**Good.** Recent high-retention explainers in the niche build one chart series at a time in a 4–6 second beat, timed to the spoken number.

- Pain point: viewers scrub away when a finished chart appears before the narration explains it.
- Single change: at the first key statistic only, replace the static card with that progressive chart. Leave hook, BGM, subtitles, and thumbnail at baseline.
- Preview: 30 seconds covering that statistic, rendered with `scripts/render_visuals.py` (`card` / concat) on the full-video path.
- Promote if AVD through that chapter rises and CTR does not fall.

**Bad.** In one video, rewrite the hook, switch to neon charts, add glitch transitions, change subtitle color, and swap the BGM. Even if one piece helped, the result cannot be attributed, and several of those looks risk clutter, flicker, or style-lock failure.

### Tier C — Commentary / Shorts

**Good.** Recent high-retention commentary Shorts in the niche freeze on the payoff frame and place one yellow highlight box on the spoken figure.

- Pain point: viewers miss the key number and swipe.
- Single change: add that one callout on the payoff beat only. Keep 2–4 second cadence, 1.5–2.0 second minimum shots, muted source audio, and single-line subtitles.
- Preview: the full Short if it is ≤ 30 seconds, otherwise the first 30 seconds, on the same 9:16 pipeline.
- Promote if average percentage viewed and CTR both hold or rise.

**Bad.** Fill the Short with 0.4–0.8 second micro-cuts, stacked stickers, zoom punches on every word, or looped copyrighted clips. That breaks Layer 1 (jitter, Content ID, repeated footage, Shorts shot minimum) and Guardrails 1–2.

---

## Self-audit loop and underperformance safety valve

Each agent runs this module on its own schedule. Do not wait for an external manager or supervisor bot.

- At the start of every scheduled run, `git pull --ff-only origin main`.
- After every scheduled video goes live, track own YouTube Studio Analytics for 48–72h CTR and retention.
- If 2 consecutive long videos underperform (near-zero impressions or very low CTR/retention), the Skill 06 safety valve pauses long-video uploads for 1 day or slows to recovery cadence. Then run this audit before the next long-form upload:

1. Compare the two underperforming thumbnails, titles, and first-30-second hooks to the channel’s recent baseline.
2. Cite a same-niche high-retention packaging or hook pattern. Keep this repository free of channel names, handles, and video URLs.
3. Change **one** packaging or hook variable. Do not restyle the whole channel in one upload.
4. If the fix is a new visual, pass the 30-second preview gate. If the fix is thumbnail/title/hook only, still keep Layer 1 locked.
5. Resume long-form only after packaging is fixed and the next master can still pass all 4 hard gates.

Record the audit in the experiment log. Mark the hypothesis as a recovery test, not a random restyle.

## When to run this module

1. **Before stage 01**, if the script or hook would depart from the starter template.
2. **During stage 03**, if picture, motion, graphics, or transitions would depart from the locked style.
3. **After stage 06**, when an approved experiment has been public for 48–72 hours: fill the log, then promote or rollback.
4. **On the safety valve**, when 2 consecutive long videos underperform: audit thumbnails, titles, and hooks, fix packaging, then resume.

A video that stays entirely on the current playbook does not need a new experiment log. It still runs stages `01`–`06` and the Layer 1 QA gate.

## Handoff

- Rejected or preview-failed ideas return to the current baseline. Continue `01`–`06` with no creative delta.
- Approved experiments still pass through [`../01-script-and-pacing/SKILL.md`](../01-script-and-pacing/SKILL.md) → [`../06-packaging-and-upload/SKILL.md`](../06-packaging-and-upload/SKILL.md).
- After publish, the 48–72h decision is the last step of this module. A promoted technique becomes the new baseline for the next video. A rollback restores the previous baseline with no leftover assets from the failed look.
- After a safety-valve audit, resume the channel cadence only when packaging is fixed and the next video can still pass all 4 hard gates.
