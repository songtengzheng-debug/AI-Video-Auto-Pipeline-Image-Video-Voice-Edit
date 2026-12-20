# 06 — Packaging and Upload (v2.8)

Final stage. Package a QA-cleared master. Do not publish through an unresolved copyright check or a missing bilingual CC track. This agent publishes itself after all 4 hard gates PASS. Do not wait for an external manager, supervisor bot, or human approval.

Consult [`../08-personal-ip-and-anti-template/SKILL.md`](../08-personal-ip-and-anti-template/SKILL.md) before locking the title and again on upload.

## Thumbnail (high CTR)

- One dominant subject, readable at mobile size.
- High contrast; limited text (about 3–5 words) if text is used at all.
- Thumbnail language matches the first-15-seconds look (90/10 rule).
- Follow the channel IP Bible thumbnail layout signature and locked palette (2 primary + 1 accent).
- No fake play buttons, no misleading faces or numbers, no copied competitor art.
- Export 1280×720 for long-form; Shorts use a clear first frame plus optional custom cover where the studio allows it.

## Title, description, chapters

**Title:** specific outcome or contrast, no ALL-CAPS spam, no false urgency.

**Top-20 Competitor Title Differentiation:** before locking a title, inspect the top ~20 YouTube results for the main keyword. Deliberately avoid cloned title formulas and clichés. Differentiate the angle — mistake / why-not / hidden-cost / contrast — instead of a generic “How to.” Record the keyword, the cloned formulas avoided, and the chosen angle in the channel’s local `IP_BIBLE.md` ledger. Keep this public repository free of competitor channel names, handles, and video URLs.

**Blueprint logging:** write this video’s narrative blueprint code (`A` / `B` / `C` / `D`), hook type, and opening visual rhythm into the local ledger before Public. Confirm none of those three repeated the previous video.

**Description template:**

```text
One-sentence payoff.

What this video covers:
- Point 1
- Point 2
- Point 3

Chapters:
0:00 Hook
0:30 Context
...

Sources and licenses:
- BGM: title / license / attribution if required
- Stock: library names

Captions: primary-language hard-sub (Tier B/C) plus uploaded Chinese (Traditional) and English CC tracks.
```

**Chapters:** first stamp `0:00`, at least three chapters on long-form, labels that match the spoken structure.

## Channel region and upload language

Set studio defaults to match the channel language.

- English channels: **United States** + **English (United States)**
- Chinese channels: the matching Traditional Chinese region and **Chinese (Traditional)** language pair
- Other languages: the matching primary region and language pair for that channel

Apply the channel primary language to title, description, and default audio language. Captions still include **both** `zh-Hant` and `en`.

## Unlisted / Private first, then self-publish

1. Keep the upload **Unlisted** or **Private** while packaging, copyright checks, and CC upload finish.
2. Complete all 4 hard gates from [`../05-qa-and-copyright/SKILL.md`](../05-qa-and-copyright/SKILL.md):
   1. `scripts/full_video_qa.py` returns **PASS**.
   2. `scripts/check_bilingual_srt.py` returns **PASS**.
   3. YouTube Studio **Checks (Copyright)** shows **0 issues / no Content ID claims**.
   4. YouTube Studio **Subtitles (字幕)** has **BOTH** `zh-Hant` and `en` `.srt` tracks uploaded.
3. Complete the Module 08 packaging gates: Top-20 title differentiation, blueprint `A/B/C/D` logged, and the Altered / Synthetic content disclosure check below.
4. **If ANY gate fails:** do not publish. Diagnose the exact failure and timestamp, fix the root cause, re-render or re-upload, and re-run QA until **ALL 4 gates PASS**.
5. **Once ALL 4 gates PASS** and the Module 08 packaging gates are recorded: immediately switch visibility to **Public**. Do not wait for human or external manager approval.

## One-line post-publish notification

Right after switching to Public, post a concise one-line confirmation in chat with the public YouTube URL, video type (Long / Short), and `QA PASS (Copyright 0, ZH+EN CC)`:

```text
Published Long: <public YouTube URL> — QA PASS (Copyright 0, ZH+EN CC)
```

```text
Published Short: <public YouTube URL> — QA PASS (Copyright 0, ZH+EN CC)
```

The owner should receive only clean published links. A status sentence without the public URL is incomplete delivery.

## Self-scheduling, cadence, and safety valve

Each agent maintains its own recurring production schedule. Do not wait for external nudging.

- Always `git pull --ff-only origin main` at the start of every scheduled run.
- Track own recent YouTube Studio Analytics (48–72h CTR and retention).
- Keep a sustainable cadence the pipeline can QA. Do not batch-publish unfinished files. Quality beats a forced daily long. New channels use this differentiated guide:

| Channel format | Long-form cadence | Shorts cadence |
| --- | --- | --- |
| **Ultra-long Sleep / Ambient (3–4h)** | 1 long every 3–4 days (2/week) | 1 daily Short |
| **Deep Narrative / Historical Storytelling / True Mystery / Business Scandals (12–25m)** | 1 long every 2 days (3–4/week) | 1–2 daily standalone Shorts |
| **Fast Stick-Figure / Psychology Explainer (8–12m)** | 1 long every 1–2 days (4–5/week) | 2 daily standalone Shorts |

Do not force 1 long video per day across every genre. Ultra-long sleep uploads spaced 3–4 days apart avoid self-cannibalizing long-tail recommendations.

Publish safety valve: if `full_video_qa.py` failed, if bilingual SRT QA failed, if Unlisted/Private Content ID is not clean, if either CC track is missing, if the thumbnail/title overclaims, if Top-20 title differentiation was skipped, if the blueprint code was not logged, or if a required Altered / Synthetic disclosure box is unchecked, **do not publish**.

**Autonomous Safety Valve:** if 2 consecutive long videos underperform (near-zero impressions or very low CTR/retention):

1. Automatically pause long-video uploads for 1 day, or slow down to recovery cadence (about half the tier’s long-form rate).
2. Run a Module 07 Creative Evolution audit on thumbnails, titles, and hooks. See [`../07-creative-evolution/SKILL.md`](../07-creative-evolution/SKILL.md).
3. Fix packaging, then resume the normal cadence.

Shorts may continue during a long-video pause when they still pass all 4 hard gates.

## Dual YouTube CC tracks (long-form and Shorts)

Upload **both** caption tracks even when Tier B/C already burned the primary language. Tier A still uploads both tracks when the video has speech. The same rule applies to Shorts.

In YouTube Studio, open the video (or Short) → **Subtitles** (字幕):

1. Confirm `<slug>.zh-Hant.srt` and `<slug>.en.srt` already passed bilingual QA.
2. Add language **Chinese (Traditional)** (`zh-Hant` / `zh-TW`) and upload `<slug>.zh-Hant.srt`.
3. Add language **English** (`en`) and upload `<slug>.en.srt`.
4. Switch to Public only after both tracks show as uploaded **and** the other 3 hard gates PASS.

Why both tracks are mandatory:

- The primary language stays visible on screen for the channel audience.
- International or bilingual viewers can toggle YouTube CC to the secondary language at any time.
- YouTube search indexes both languages accurately.
- Clean 1:1 bilingual `.srt` files prepare the workflow for future YouTube Multi-Language Audio (多音軌).

Do not upload only the primary-language track. Do not upload a secondary track whose cue count or timestamps drifted from the primary file.

## YouTube Studio Altered / Synthetic content disclosure check

Mandatory on every upload, long-form and Shorts.

If a video contains **realistic** AI-generated visuals or realistic synthetic voices depicting real people, events, or scenes that could be mistaken for real footage, check YouTube’s **“Altered or synthetic content”** disclosure box on upload. Studio may label the same control **AI use**.

Stylized animations such as stick figures, pure text / data cards, or clearly stylized illustrations do **not** require over-checking.

Record `required-and-checked` or `not required` in the local ledger. Do not skip the check. Do not switch to Public while a required disclosure is still unchecked.

## Done

The video is done only when stages 01–06 are complete, all 4 hard gates PASS, Top-20 title differentiation is done, the blueprint code is logged, the Altered / Synthetic disclosure check is recorded, packaging defaults are set, visibility is **Public**, and the one-line published-link confirmation is posted.

If this upload carried a Module 07 experiment, keep the experiment log open until the 48–72h CTR/AVD promote-or-rollback decision in [`../07-creative-evolution/SKILL.md`](../07-creative-evolution/SKILL.md).
