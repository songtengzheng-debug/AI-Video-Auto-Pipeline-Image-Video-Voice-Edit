# 06 — Packaging and Upload (v2.2)

Final stage. Package a QA-cleared master. Do not publish through an unresolved copyright check.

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

Captions: burned-in (Tier B/C) plus uploaded CC track when speech is present.
```

**Chapters:** first stamp `0:00`, at least three chapters on long-form, labels that match the spoken structure.

## Channel region and upload language

Set studio defaults to match the channel language.

- English channels: **United States** + **English (United States)**
- Other languages: the matching primary region and language pair for that channel

Apply the same language to title, description, captions, and default audio language.

## Upload cadence and safety valve

- Keep a sustainable cadence the pipeline can QA. Do not batch-publish unfinished files.
- Safety valve: if `full_video_qa.py` failed, if Private Content ID is not clean, or if the thumbnail/title overclaims, **do not publish**.
- After a public or scheduled upload, share the watch link. A status sentence without a link is incomplete delivery.

## CC track

Upload a caption track even when Tier B/C already burned subtitles. Tier A still uploads CC when the video has speech.

## Done

The video is done only when stages 01–06 are complete, QA exited 0, Private copyright checks are clean, and packaging defaults are set.

If this upload carried a Module 07 experiment, keep the experiment log open until the 48–72h CTR/AVD promote-or-rollback decision in [`../07-creative-evolution/SKILL.md`](../07-creative-evolution/SKILL.md).
