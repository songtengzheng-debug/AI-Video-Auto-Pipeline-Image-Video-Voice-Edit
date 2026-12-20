# Specialist — Knowledge Motion and Paper Thumbnail (v3.1)

Load this module for **Business / Finance / Current Affairs / Knowledge** channels, including Chinese commentary and brand case studies.

Core Skills `01`–`08` still run in order. This specialist adds storyboard shot lists, visual-density checks, modular data cards, and high-CTR paper / editorial thumbnails. It does **not** replace voiceover, single-line hard-subs, dual ZH/EN CC, or the four monetization guardrails.

Upstream methods distilled here:

- [xiazhuo123456789/vibe-knowledge-video](https://github.com/xiazhuo123456789/vibe-knowledge-video)
- [heshamadel1/ctrl-h](https://github.com/heshamadel1/ctrl-h)
- [Praduan-1510/motion-film](https://github.com/Praduan-1510/motion-film)
- [aakashH242/video-director](https://github.com/aakashH242/video-director)
- [jiazehe0818/director-skills](https://github.com/jiazehe0818/director-skills)

## Quality-floor overrides (read first)

| Incoming habit | Suite rule |
| --- | --- |
| Knowledge film with no voiceover, bilingual stacked on-screen lines | This suite keeps Skill 02 narration. Hard-burn **one** primary language. Dual language lives in the two `.srt` tracks. |
| Caption ≤ 20 CJK characters | Skill 04 stays at CJK ≤ 16 and Latin ≤ 42, single line. |
| Karaoke word flash / optional captions | Tier B/C and all Shorts still hard-burn the primary language. |
| Same paper-card template every upload | A paper look may stay as channel craft. Do not stamp the same card frame, headline box, or decorative chart onto every cut. Narrative blueprint, hook type, and opening visual rhythm still rotate (Skill 08). |
| Copy a model channel’s thumbnail wording | Study the pattern. Do not copy titles, art, or handles. Top-20 differentiation still applies. |
| Integer crop zoom on a paper plate | Forbidden. Use `scripts/render_visuals.py` or float transforms. |

## Storyboard shot list

Write the shot list **after** `script.json` is locked and **before** picture build. One row per shot:

```text
Shot:
Start–end (from mixed VO, not guessed):
Duration (s):
Shot size: wide | medium | close | card | chart | document
Camera: hold | slow float push | lateral reveal
Action:
On-screen text / card:
Callout:
Sound / subtitle note:
Continuity (left/right, prop state):
```

Rules:

- One shot size per row. Change size by cutting to the next shot.
- Add durations and compare the total to the mixed voiceover. Flag a mismatch before render.
- Mark time jumps in the table so a later state change is not treated as a continuity error.
- Check the table against the script: no missing beat, number, or source card.
- For a new look, storyboard and preview the first 30 seconds on the full pipeline (Skill 03 / Module 07).

Script breakdown before the table:

1. Read the whole script.
2. Split into beats. Keep the script’s own numbering.
3. One line per beat: what happens, and what the viewer should understand.
4. Pair each beat with a picture job that matches the spoken person, place, object, era, or metaphor: document, verified chart, map, comparison, reconstruction, or host card.
5. Mark any unverified fact as unverified. Do not put a guessed number on screen. Draw a chart only when it plots verified narration data, and style it fresh for that beat.

## Visual density and timeline check

Match density to the locked tier. Do not import a one-size “always moving” rule into Tier A.

| Tier | Density target | Hold rule |
| --- | --- | --- |
| A | Chapter-scale change | A still may last tens of seconds. |
| B | Meaningful change every 4–8 s | A card may hold while a number builds, then the next brick enters. |
| C / Shorts | Change every 2–4 s; shot ≥ 1.5–2.0 s | No 0.4–0.8 s micro-cuts. |

Density checks:

- Adjacent 2 seconds on Tier C, or 4–8 seconds on Tier B, need a readable change: new card, new number, new crop, or a new comparison side.
- If text stays up longer than the tier window, the picture still needs a small supporting motion or a new annotation. The motion must stay smooth.
- One subject moves at a time. After an element exits, leave a short gap before the next element enters the same region.
- About one fifth of knowledge beats may reuse the current picture when the line is a question, a name, a citation, or a transition. Do not invent a new graphic for every clause.
- Cover the captions and read only the picture. The shot should still show what is being explained.
- Every on-screen number is spoken, sourced, or labeled as a schematic. Simulated counters use a fixed seed and actually count.

Timeline hygiene:

- Final times come from the mixed voiceover.
- Do not hard-code leftover offsets from a previous video.
- `scripts/full_video_qa.py` still fails repeated footage, jitter, flicker, stacked subs, and loudness misses.

## Modular data and comparison cards

Reuse Skill 08 bricks. Give each brick one job:

| Brick | Use when | On-screen rule |
| --- | --- | --- |
| Data card | One figure, date, or rank | Big number, short label, source line. Number equals the spoken number. |
| Split-screen compare | Two options, eras, or outcomes | Same scale on both sides. One divider. Labels stay out of the subtitle band. |
| Map / timeline | Sequence or place | One highlighted node at a time. |
| Document / paper card | Filing, headline, quote, filing excerpt | Recreate or crop a cleared source. Mark schematics. Keep type readable at phone size. |
| Before → after | A value changed | Left value struck or muted; right value in the accent color. |
| Process / queue | Ordered steps | One active step. Do not light the whole chain at once. |

Card craft:

- Text stays inside the card. Shorten the line before shrinking type into unreadability.
- At most one idea per card. Two cards may share a compare layout.
- Accent color has one meaning per video (risk, payoff, or the host’s verdict). Do not recolor the same accent for decoration.
- Paper / editorial look: cream or newsprint ground, ink type, one highlighter stroke, optional before/after cards. Lock the palette in the IP Bible. Do not copy another channel’s logo, tagline, or icon row.

## High-CTR paper / editorial thumbnail

Skill 06 still owns packaging. For knowledge channels, prefer this paper / editorial layout unless the IP Bible already locks a different signature:

- Canvas `1280x720`.
- One focal object or document crop, readable at mobile size.
- Two short headline lines, about 3–5 words total if text is used. Line 2 may sit on a highlighter bar.
- Optional before/after pair: left muted with a strike, right in the accent color.
- Keyword pill in the channel accent. No fake play button. No copied competitor art.
- Thumbnail language matches the first 15 seconds (90/10 rule).
- Keep the channel thumbnail signature: subject placement, type treatment, color block.

Title lock still requires Top-20 inspection and a differentiated angle (mistake / why-not / hidden-cost / contrast).

## Knowledge narrative arc (inside the rotated blueprint)

The four Skill 08 blueprints still rotate. Inside the chosen blueprint, a knowledge episode usually needs:

1. Hook: paradox, number, or unanswered question.
2. Anchor: date, filing, chart, or primary document.
3. Mechanism: one clean simulation or card sequence.
4. Turn: the counter-intuitive result.
5. Landing: what the viewer can do with it, plus the signature segment.
6. Close: source note when the claim needs one. No empty “future looks bright” wrap-up.

Humanize the narration with [`../humanize-writing-zh-en/SKILL.md`](../humanize-writing-zh-en/SKILL.md) before the Line-Out Test.

## Motion implementation notes

- Prefer original cards, verified charts, and document recreations over looping B-roll. Do not reuse one decorative chart as wallpaper.
- HTML/SVG/Canvas or the suite CLIs are enough. Render programmatic scenes with [`../../../scripts/render_html_scene.py`](../../../scripts/render_html_scene.py) and drive frames from absolute time.
- Business Downfalls beats should prefer verified stock/revenue charts, filing cards, and mechanism boards built as original HTML/SVG scenes. History / map knowledge beats should prefer dated route maps and timelines. Survival schematics should prefer step diagrams. World Mysteries beats should prefer place maps and evidence boards. Restyle every scene. Do not reuse one decorative chart or one identical HTML template as wallpaper.
- Keep logos, labels, and factual geometry in editable layers. Generated pixels are atmosphere, not a fake UI.
- A 16:9 knowledge master still needs Shorts-safe reframing if a vertical cut is published. Load [`../shorts-safe-zone-and-export-qa/SKILL.md`](../shorts-safe-zone-and-export-qa/SKILL.md) for every Short.

## Handoff

Pass the shot list, card plan, and picture-locked MP4 to Skill 04. Log the blueprint and thumbnail angle in the local IP Bible ledger.
