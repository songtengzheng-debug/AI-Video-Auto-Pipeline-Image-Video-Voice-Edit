# 06 — Packaging and Upload (v2.3)

Final stage. Package a QA-cleared master. Do not publish through an unresolved copyright check or a missing bilingual CC track.

## Thumbnail (high CTR)

- One dominant subject, readable at mobile size.
- High contrast; limited text (about 3–5 words) if text is used at all.
- Thumbnail language matches the first-15-seconds look (90/10 rule).
- No fake play buttons, no misleading faces or numbers, no copied competitor art.
- Export 1280×720 for long-form; Shorts use a clear first frame plus optional custom cover where the studio allows it.

## Title, description, chapters

**Title:** specific outcome or contrast, no ALL-CAPS spam, no false urgency.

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

## Upload cadence and safety valve

- Keep a sustainable cadence the pipeline can QA. Do not batch-publish unfinished files.
- Safety valve: if `full_video_qa.py` failed, if bilingual SRT QA failed, if Private Content ID is not clean, if either CC track is missing, or if the thumbnail/title overclaims, **do not publish**.
- After a public or scheduled upload, share the watch link. A status sentence without a link is incomplete delivery.

## Dual YouTube CC tracks (long-form and Shorts)

Upload **both** caption tracks even when Tier B/C already burned the primary language. Tier A still uploads both tracks when the video has speech. The same rule applies to Shorts.

In YouTube Studio, open the video (or Short) → **Subtitles** (字幕):

1. Confirm `<slug>.zh-Hant.srt` and `<slug>.en.srt` already passed bilingual QA.
2. Add language **Chinese (Traditional)** (`zh-Hant` / `zh-TW`) and upload `<slug>.zh-Hant.srt`.
3. Add language **English** (`en`) and upload `<slug>.en.srt`.
4. Publish or schedule only after both tracks show as uploaded.

Why both tracks are mandatory:

- The primary language stays visible on screen for the channel audience.
- International or bilingual viewers can toggle YouTube CC to the secondary language at any time.
- YouTube search indexes both languages accurately.
- Clean 1:1 bilingual `.srt` files prepare the workflow for future YouTube Multi-Language Audio (多音軌).

Do not upload only the primary-language track. Do not upload a secondary track whose cue count or timestamps drifted from the primary file.

## Done

The video is done only when stages 01–06 are complete, QA exited 0, bilingual SRT QA passed, both YouTube CC tracks are uploaded, Private copyright checks are clean, and packaging defaults are set.

If this upload carried a Module 07 experiment, keep the experiment log open until the 48–72h CTR/AVD promote-or-rollback decision in [`../07-creative-evolution/SKILL.md`](../07-creative-evolution/SKILL.md).
