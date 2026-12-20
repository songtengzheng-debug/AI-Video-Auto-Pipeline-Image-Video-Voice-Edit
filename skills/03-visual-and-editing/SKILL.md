# 03 — Visuals and Editing (v3.1)

Third stage. Build picture to the locked `channel_tier` and the mixed soundtrack length.

Follow the channel’s local `IP_BIBLE.md`: locked palette (2 primary + 1 accent), thumbnail layout signature, character/mascot consistency where used, and modular visual bricks assembled inside the rotated blueprint. See [`../08-personal-ip-and-anti-template/SKILL.md`](../08-personal-ip-and-anti-template/SKILL.md).

## Creative freedom (“Less Rigid Formula, Better Craft”)

Invent fresh visual storytelling for the genre. Do not freeze every episode onto one cookie-cutter slide kit.

Allowed looks include cinematic historical art, documentary scene reconstructions, custom maps and diagrams, hand-drawn stick-figure humor, and peaceful slow ambient nature for sleep. A data card, split-screen, map, or callout is a tool for one beat. It is not a HUD that stays glued to every cut.

Keep only the true non-negotiable guardrails: zero copyright infringement, zero spend (pair generation with the public `AI-` free-quota skill), smooth anti-flicker motion, expressive narrative voiceover, bilingual `zh-Hant` + `en` CC `.srt` tracks, and self-QA before publishing.

## Hard bans (v2.8 visual QA failures)

These four failures are forbidden on every long-form video and every Short:

1. **Repetitive overlay / HUD template.** Do not stamp one fixed overlay frame — same corner badge, same headline box, same fake decorative chart, same bottom progress bar — across consecutive scenes.
2. **Solid-color text-swap opening.** Do not open with more than **10 seconds** of plain solid-color title cards or text-swap slides. Real visual storytelling, custom scene art, or documentary imagery must appear **within the first 3 seconds**.
3. **Fake or decorative charts.** Do not draw a bar, line, map, or timeline unless it plots real verified data from the narration. Style that graphic fresh for the beat. Never reuse one decorative chart as wallpaper.
4. **Semantically unrelated stock.** Every visual clip or generated scene must directly depict the person, place, object, era, or metaphor being narrated at that moment. Generic filler (for example orchard footage during a media-empire beat) fails.

## Hybrid visual stack

Use a mix that serves the spoken beat:

- copyright-safe stock (Pexels / Pixabay / Mixkit or equivalent cleared libraries), only when the clip matches the narration
- original graphics, verified charts, maps, and cards
- freeze-frames with callout / zoom boxes when a callout earns the beat
- short **muted** clips
- side-by-side comparisons
- progressive infographics via `matplotlib`, `playwright`, or `manim`
- programmatic HTML + CSS + SVG + GSAP / Canvas scenes rendered with [`scripts/render_html_scene.py`](../../scripts/render_html_scene.py)
- custom scene art, reconstructions, stick-figure staging, or ambient nature plates that fit the genre

Dynamic copyrighted inserts stay 1–3 seconds. Never loop them past 6 seconds. Never play official trailers as continuous B-roll.

## 90/10 rule

Spend scarce generation budget on:

1. the thumbnail
2. the first 15 seconds

The remaining runtime uses the hybrid stack above. Pair any image or video generation with the public `AI-` free-quota skill so the pipeline stays at zero spend. Do not burn the whole generation budget on mid-roll wallpaper.

## Pacing reminder

- Tier A: slow motion / chapter crossfades; no 2–3s rapid cuts. Intentional calm holds are allowed.
- Tier B: meaningful change every 4–8 seconds. A verified chart or map may hold while the spoken number builds, then the next picture enters.
- Tier C and all Shorts: change every 2–4 seconds.
- Shorts single-shot minimum duration: **1.5–2.0 seconds**. Avoid 0.4–0.8s micro-cuts and sudden framing or zoom jumps on the same image.
- Layout, type treatment, and shot grammar may vary by genre. Pacing, copyright, anti-jitter, and the four hard bans stay locked.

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

Any 30-second test clip **must** use the exact same rendering pipeline and visual style as the full video. If the preview uses Ken Burns stills, callouts, and card graphics, the full video uses that same stack — not a cheaper substitute look. Style lock keeps the pipeline honest. It does not require the same overlay, headline box, or decorative chart on every cut.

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

## Programmatic Code Animation Engine (v3.1)

Original HTML/SVG animation is a first-class visual tool beside custom illustrations. Use it to beat generic AI slideshow / stock-collage pictures at $0.

Write a self-contained scene. Start from [`../../templates/html_scene.template.html`](../../templates/html_scene.template.html) and restyle it for the spoken beat. Allowed scene types include animated timelines, interactive-looking maps, verified brand-downfall stock/revenue charts, historical troop/route maps, survival schematics, 2D stick-figure acting and expressions, and kinetic callouts.

Rules:

- Drive motion from absolute time. Expose `window.seekToTime(t)` or `window.render(t)`. Set `window.SCENE_DURATION`.
- Use float transforms. Do not snap positions to integer pixels.
- Wait for `document.fonts.ready` before capture.
- Render with the suite helper:

```bash
python3 scripts/render_html_scene.py \
  --html scene.html \
  --out scene.mp4 \
  --duration 4 \
  --aspect 16:9
```

- Delivery: **30fps**, **1920x1080** long-form, **1080x1920** Shorts (`--aspect 9:16`).
- Keep vector edges crisp. Zero flicker. Zero jitter.
- Reuse modular components. Do not stamp one identical HTML template across consecutive scenes or consecutive videos.
- Charts, maps, and timelines still plot verified narration data only.
- Burn subtitles **after** the HTML picture is locked.

Tier use:

- Tier B Stickman, Business Downfalls, History Maps/Timelines, Survival Schematics, and World Mysteries should use this engine on beats that need original diagrams, maps, charts, or character acting.
- Tier A Bible Sleep keeps serene painterly / ambient visuals. Do not import kinetic HTML explainers into sleep longs.

Paid promo / SaaS animation tools are forbidden. GSAP is free to use under its current no-charge license; vendor or load it without putting keys in the HTML. Remotion stays optional and is not unrestricted MIT.

## Handoff

Deliver a picture-locked MP4 (no burned subtitles yet) to [`../04-subtitles-and-alignment/SKILL.md`](../04-subtitles-and-alignment/SKILL.md).
