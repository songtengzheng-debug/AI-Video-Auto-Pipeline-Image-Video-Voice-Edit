# 03 — Visuals and Editing (v2.0)

Third stage. Build picture to the locked `channel_tier` and the mixed soundtrack length.

## Hybrid visual stack

Use a mix of:

- copyright-safe stock (Pexels / Pixabay / Mixkit or equivalent cleared libraries)
- original graphics, charts, and cards
- 1–3s freeze-frames with yellow callout / zoom boxes
- short 1–3s **muted** clips
- side-by-side comparisons
- progressive infographics via `matplotlib`, `playwright`, or `manim`

Dynamic copyrighted inserts stay 1–3 seconds. Never loop them past 6 seconds. Never play official trailers as continuous B-roll.

## 90/10 rule

Spend AI image-generation budget on:

1. the thumbnail
2. the first 15 seconds

The remaining runtime uses the hybrid stack above. Do not burn the whole generation budget on mid-roll wallpaper.

## Pacing reminder

- Tier A: slow motion / chapter crossfades; no 2–3s rapid cuts.
- Tier B: meaningful change every 4–8 seconds.
- Tier C and all Shorts: change every 2–4 seconds.

## Visual Style Lock

Zero preview-vs-full bait-and-switch.

Any 30-second test clip **must** use the exact same rendering pipeline and visual style as the full video. If the preview uses Ken Burns stills, yellow callouts, and card graphics, the full video uses that same stack — not a cheaper substitute look.

## `scripts/render_visuals.py`

```bash
python3 scripts/render_visuals.py kenburns --image still.jpg --out kb.mp4 --duration 4 --aspect 16:9
python3 scripts/render_visuals.py callout --input still.jpg --out call.mp4 --box 0.2,0.3,0.5,0.3 --label "Key figure" --duration 2
python3 scripts/render_visuals.py sidebyside --left a.jpg --right b.jpg --out ab.mp4 --left-label Before --right-label After
python3 scripts/render_visuals.py card --title "Margin" --value "42%" --subtitle "Year over year" --out card.mp4 --engine pillow
python3 scripts/render_visuals.py concat --out cut.mp4 --aspect 16:9 --transition fade kb.mp4 call.mp4 ab.mp4 card.mp4
```

Modes:

| Mode | What it does |
| --- | --- |
| `kenburns` | FFmpeg `zoompan` Ken Burns with exact fps, duration, and resolution (`1920x1080` or `1080x1920`). Source is upscaled first so integer pan steps do not jitter at the edges. |
| `callout` | Freeze-frame with a yellow highlight/callout box (Pillow; FFmpeg encode) and optional zoom. |
| `sidebyside` | Horizontal comparison with labels. |
| `card` | Infographic/stat card via Pillow or Matplotlib. |
| `concat` | Assemble clips with cut or fade transitions into 16:9 or 9:16 MP4. |

`--aspect 9:16` selects 1080×1920. Override with `--width` / `--height` when needed.

Mux the mixed soundtrack after picture lock. Keep source-clip labels small and out of the subtitle band.

## Handoff

Deliver a picture-locked MP4 (no burned subtitles yet) to [`../04-subtitles-and-alignment/SKILL.md`](../04-subtitles-and-alignment/SKILL.md).
