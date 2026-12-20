# Specialist — Shorts Hooks and Muse OS (v2.8)

Load this module for **every Short** and every 9:16 export. Pair it with [`../shorts-safe-zone-and-export-qa/SKILL.md`](../shorts-safe-zone-and-export-qa/SKILL.md).

Core Skills `01`–`08` still run in order. This specialist adds Reach vs Monetization classification, a 3-layer hook, a 5-candidate scoring rubric, loop design, post-publish VVSA diagnosis, and the Shorts-to-long-form bridge. It does **not** relax zero-jitter, single-line hard-subs, dual ZH/EN CC, or the four hard gates.

Upstream methods distilled here: Muse Shorts operating system, 3-second hook QA, and truth-over-folklore analytics rules from the v2.7 source pack. This repository does not vendor those trees.

## Quality-floor overrides (read first)

| Incoming habit | Suite rule |
| --- | --- |
| On-screen hook text of 3–7 words as the only caption | Hook text may sit in the safe box. Spoken lines still burn as **single-line** primary-language hard-subs after picture lock. |
| Karaoke / active-word highlight captions | Forbidden. Skill 04 stays single-line, `WrapStyle: 0`. |
| Community VVSA bands treated as YouTube thresholds | VVSA bands below are community heuristics. Record the real Studio number. Missing metrics stay unknown, never `0`. |
| Wait for a human to review Analytics | This suite self-QAs and self-schedules on T-1 after the four hard gates PASS. Diagnosis happens after the video goes live. |
| Subscribe CTA in the last 5 seconds | A loop or a Related Video bridge beats a subscribe ask. |
| Solid-color text-swap title card as the opening | Real scene art or the matching visual must appear within the first 3 seconds. Do not stamp one HUD onto every Shorts cut. |

## Reach Mode vs Monetization Mode

Classify **every** Short as exactly one mode before drafting. Mixing both modes in one Short weakens both.

| Mode | Job | Typical length | Audio | Bridge |
| --- | --- | --- | --- | --- |
| **Reach** | Maximize VVSA and looping | 15–45 s | Original audio preferred; a cleared trending bed is allowed only when it stays copyright-safe | Optional |
| **Monetization / channel-building** | Keep the full revenue share and feed long-form | 30–60 s | Original audio required | Required when a same-topic long-form video exists |

A Short under 15 seconds can be watched to 100% and still fail because absolute watch time is too low. Prefer the 30–45 s sweet spot unless the channel locked another Shorts length.

## 3-layer hook (write this before the body)

The first 3 seconds run on three layers in parallel from frame 1:

1. **Visual:** frame one already shows the payoff, conflict, or result. No logo, no animated intro, no “welcome back”.
2. **Spoken:** the first line lands within about 1.5 seconds, led by a concrete stake or payoff, said once, with no warm-up.
3. **On-screen text:** 3–5 words, large, high contrast, inside the Shorts safe box. Compress and sharpen the spoken line. Do not repeat it verbatim. The line must read on mute.

Default 30–45 s escalation frame, still a standalone Skill 01 script:

| Window | Job |
| --- | --- |
| 0–3 s | 3-layer hook |
| 3–8 s | Escalation 1: twist, raised stakes, or a concrete new detail |
| 8–25 s | Escalation 2, with one re-hook around 8–10 s |
| ~25–38 s | Payoff: deliver exactly what the hook promised, and show the result |

Join beats with **but / therefore**. A beat joined only by “and then” can be cut.

## 5-candidate hook scoring (0–10)

Write **five** hook candidates, one from each pattern:

1. **Extreme number** — the biggest true number in the story.
2. **Contradiction** — two facts that should not both be true.
3. **Open question** — a question the viewer cannot answer yet.
4. **Mistake warning** — the costly error the video prevents.
5. **Before/after gap** — show the end state first, then rewind.

Score each candidate 0–2 on five checks (max 10):

| Check | 2 points when |
| --- | --- |
| Curiosity | The viewer needs the answer, not just the topic |
| Clarity muted | Understandable with sound off, in one glance |
| Specificity | A number, name, or concrete image |
| Payoff honesty | The video genuinely delivers this promise |
| Visual match | Frame one can show it, not just say it |

Keep the highest scorer. Show the runner-up in the local ledger. **If all five score under 6, fix the topic angle, not the wording.** A number in the hook must match narration, labels, title, thumbnail, and caption.

## 4 loop types

Write one loop type into the script. The last line must land cleanly into the first. No “thanks for watching”.

| Loop | How it works |
| --- | --- |
| **Visual** | Last frame matches the first |
| **Audio** | Last line rhythms cleanly into the opening line |
| **Question** | The ending makes the opening line mean something different |
| **Cliff** | End on a tease; the payoff opens the next loop |

## 4 hook pressure tests

Run all four before locking the script:

1. **Muted test** — understandable with sound off?
2. **Eyes-away test** — audio alone still holds?
3. **Glance test** — the idea lands in a 0.5-second look?
4. **Alignment test** — do all 3 layers say the same thing?

A failed pressure test is a rewrite, not a publish.

## Ordered post-export QA (on the finished file)

Run this after Skill 04 burn-in and before Skill 05. It adds hook hygiene. It does not replace `full_video_qa.py`.

1. Frame one already shows the hook image/text. No black or logo frame longer than 0.25 s.
2. One focus per scene. Labels, characters, and cards never cover each other.
3. Every on-screen number matches the script and the title.
4. Hard-sub and hook text stay inside the Shorts safe box.
5. Title and thumbnail stay readable at 120 px wide. Thumbnail text adds information; it does not clone the title.
6. First spoken word starts within the first second. Narration stays clear over BGM. No clipping.
7. Picture length matches the mix. The last syllable is intact.

Fix order: hook frame first, overlaps second, numbers third, polish last. Report pass/fail with the timestamp of any failure.

## Post-publish VVSA and retention-curve diagnosis

Read YouTube Studio numbers in this order. Conclude with **one** biggest fault and **one** change. Do not invent a missing metric.

1. **VVSA first** (Viewed vs Swiped Away). Community experience: under ~60% usually flops; 70–90% usually breaks out. These are heuristics, not published YouTube thresholds. On tiny samples, never conclude from a few hundred views. Low VVSA means the first 3 seconds failed. Rewrite the opening and post it as a **new** Short.
2. **VVSA healthy, average % viewed low** — the body is bleeding. Read the curve shape:
   - Drop in the first 3 seconds → weak opening.
   - Steady mid-video bleed → missing escalation. Add a twist near 5–8 s.
   - Late drop right before the payoff → the payoff is buried. Move it earlier.
3. **% viewed over 100% but reach stuck** — the loop is firing. The limit is topic or shareability, not technique.
4. **A Short performs but earns no long-form clicks** — the bridge is missing, not a video fault.

Never mix Shorts and long-form cohorts. Rank the channel’s Shorts by multiple of the channel’s own median, never by raw views. Do not delete a weak Short; it can find an audience late. Read revenue conclusions from Engaged Views, never raw Views.

## Shorts-to-long-form Related Video bridge

When the channel has long-form, activate all three together:

1. In YouTube Studio, attach the same-topic long-form video with the official **Related video** feature.
2. In the last 5 seconds, name **one** specific long-form video and match the on-screen text. The callout is “watch the full version”, not “subscribe”.
3. Pin a comment with the link plus one specific thing only the long version has. Rule 8 allows this pin without waiting for owner approval. Any reply to a viewer still waits for explicit owner approval.

If no same-topic long-form video exists, either make the long-form video first, or accept that this Short only earns reach.

## Handoff

Return the scored hook, mode, loop type, and pressure-test result to Skill 01. After export QA, continue Skill 05. After Public, log VVSA, retention-curve shape, and any Related Video click-through in the channel-local ledger. Do not write channel handles or URLs into this repository.
