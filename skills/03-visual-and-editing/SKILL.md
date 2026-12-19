# 03 — Visuals and Editing (v2.5)

Third stage. Build picture to the locked `channel_tier` and the mixed soundtrack length.

Follow the channel’s local `IP_BIBLE.md`: locked palette (2 primary + 1 accent), thumbnail layout signature, character/mascot consistency where used, and the modular visual bricks (data card, split-screen compare, map/timeline, primary clip/illustration) assembled inside the rotated blueprint. See [`../08-personal-ip-and-anti-template/SKILL.md`](../08-personal-ip-and-anti-template/SKILL.md).

## Hybrid visual stack

Use a mix of:

- copyright-safe stock (Pexels / Pixabay / Mixkit or equivalent cleared libraries)
- original graphics, charts, and cards
- freeze-frames with yellow callout / zoom boxes
- short **muted** clips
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
- Shorts single-shot minimum duration: **1.5–2.0 seconds**. Avoid 0.4–0.8s micro-cuts and sudden framing or zoom jumps on the same image.

## Anti-Flicker & Anti-Jitter Standard

Slow Ken Burns at delivery resolution is unsafe. Integer-pixel rounding every 2–3 frames produces a ~0.85–1.0 px sawtooth wobble across the background while subtitles stay still.

Rules:

- Prefer a `static` / `hold` clip when stillness beats motion.
- Never run raw-resolution FFmpeg `zoompan` or integer `PIL.Image.crop()` for slow pan/zoom.
- Always render Ken Burns with [`scripts/render_visuals.py`](../../scripts/render_visuals.py): default **8x** lanczos supersample (`scale=8*W:8*H:flags=lanczos` before `zoompan`, then lanczos downscale to `W×H`), or `--engine pillow` with float-box `Image.resize((W, H), Image.Resampling.LANCZOS, box=(left, top, right, bottom))`.
- `--supersample` may be 6, 7, or 8. Values below 6 are rejected.
- Burn subtitles **after** motion so the text stays rock-steady. Picture lock first, then Skill 04.
- Do not jump scale or crop on the same still between adjacent Shorts shots.

## Visual Style Lock

Zero preview-vs-full bait-and-switch.

Any 30-second test clip **must** use the exact same rendering pipeline and visual style as the full video. If the preview uses Ken Burns stills, yellow callouts, and card graphics, the full video uses that same stack — not a cheaper substitute look.

A **new** visual style, effect, transition, or format must also pass the Module 07 30-second preview gate in [`../07-creative-evolution/SKILL.md`](../07-creative-evolution/SKILL.md) before a full-length render. Layer 1 of that module still forbids jitter, flicker, repeated footage, and style-lock breaks.

## `scripts/render_visuals.py`

```bash
python3 scripts/render_visuals.py kenburns --image still.jpg --out kb.mp4 --duration 4 --aspect 16:9
python3 scripts/render_visuals.py kenburns --engine pillow --image still.jpg --out kb.mp4 --duration 4 --aspect 16:9
python3 scripts/render_visuals.py static --image still.jpg --out hold.mp4 --duration 2 --aspect 16:9
python3 scripts/render_visuals.py callout --input still.jpg --out call.mp4 --box 0.2,0.3,0.5,0.3 --label "Key figure" --duration 2
python3 scripts/render_visuals.py sidebyside --left a.jpg --right b.jpg --out ab.mp4 --left-label Before --right-label After
python3 scripts/render_visuals.py card --title "Margin" --value "42%" --subtitle "Year over year" --out card.mp4 --engine pillow
python3 scripts/render_visuals.py concat --out cut.mp4 --aspect 16:9 --transition fade kb.mp4 call.mp4 ab.mp4 card.mp4
```

Modes:

| Mode | What it does |
| --- | --- |
| `kenburns` | Zero-jitter Ken Burns. Default engine supersamples 8x with lanczos, runs `zoompan` on that raster, then lanczos-downscales to `1920x1080` or `1080x1920`. `--engine pillow` uses float-box LANCZOS. |
| `static` / `hold` | Rock-steady still clip with zero motion and zero jitter. |
| `callout` | Freeze-frame with a yellow highlight/callout box (Pillow; FFmpeg encode) and optional zoom. |
| `sidebyside` | Horizontal comparison with labels. |
| `card` | Infographic/stat card via Pillow or Matplotlib. |
| `concat` | Assemble clips with cut or fade transitions into 16:9 or 9:16 MP4. |

`--aspect 9:16` selects 1080×1920. Override with `--width` / `--height` when needed.

Mux the mixed soundtrack after picture lock. Keep source-clip labels small and out of the subtitle band.

## Handoff

Deliver a picture-locked MP4 (no burned subtitles yet) to [`../04-subtitles-and-alignment/SKILL.md`](../04-subtitles-and-alignment/SKILL.md).
