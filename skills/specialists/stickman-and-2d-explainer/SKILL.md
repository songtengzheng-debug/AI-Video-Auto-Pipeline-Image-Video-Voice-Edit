# Specialist — Stickman and 2D Explainer (v2.6)

Load this module for **English stickman / science explainer** channels, and for any channel whose locked look is a reusable 2D character plus flat diagrams.

Core Skills `01`–`08` still run in order. This specialist adds character reuse, beat-synced staging, and programmatic motion. It does **not** relax zero-jitter, single-line hard-subs, dual ZH/EN CC, or the four hard gates.

Upstream methods distilled here:

- [i-amraj/free_stick_man_video_skill](https://github.com/i-amraj/free_stick_man_video_skill)
- [mdhassan91/explainer-director](https://github.com/mdhassan91/explainer-director)
- [lucasnotfound59/html-explainer-video](https://github.com/lucasnotfound59/html-explainer-video)

## Quality-floor overrides (read first)

Third-party stickman kits often ask for continuous camera drift, karaoke gold captions, or 0.5 s promo cuts. This suite keeps the v2.5 floor:

| Incoming habit | Suite rule |
| --- | --- |
| Camera never sits still | Motion is allowed only when it stays smooth. Prefer a `static` / `hold` over jitter. Never use raw-resolution `zoompan` or integer `crop()`. |
| Word-level karaoke / gold highlight captions | Tier B/C burn **single-line** primary-language hard-subs after picture lock. No stacked karaoke lines. |
| Visual change every 0.5–1 s on a promo | Shorts stay Tier C: change every 2–4 s, single-shot minimum **1.5–2.0 s**. |
| Wait for a human to approve each gate | This suite self-QAs and self-publishes after the four hard gates PASS. |
| Remotion as the default renderer | Remotion is optional and **not** unrestricted MIT. Prefer HTML/SVG + GSAP or the suite CLIs. See [`../../../docs/verified-open-source-engines.md`](../../../docs/verified-open-source-engines.md). |

Stylized stick figures do **not** require the YouTube Altered / Synthetic disclosure box. Record `not required` after the check. A realistic synthetic face still requires the box.

## Look lock

Lock one character sheet in the channel-local `IP_BIBLE.md` and reuse it:

- Head shape, stroke color, stroke width, and fill stay constant across episodes.
- Round caps and round joins on every limb.
- Expression set: idle, point, think, shock, shrug. Change expression on the spoken beat, not at random.
- Props are a closed library (card, chart, door, coin, pointer). Recolor to the IP palette (2 primary + 1 accent). Do not redraw a new mascot each video.
- Backgrounds may be procedural SVG or flat color fields. Keep one look per channel.

A new character design is a Module 07 experiment: one variable, 30-second preview on the full pipeline, then 48–72h promote or rollback.

## Beat-synced scene pacing

1. Finish the humanized script and lock `script.json`.
2. Generate the voiceover and mix with [`../../../scripts/mix_audio.py`](../../../scripts/mix_audio.py).
3. Align words. Cut scenes on narration pauses, not on guessed offsets.
4. Give each beat one teaching action: point at a card, reveal a number, compare two props, walk to a new mark.
5. Pop a label or icon on the spoken cue word. Nothing important appears early.
6. Hold the payoff pose long enough to read. Shorts shots stay ≥ 1.5–2.0 s.

Suggested Shorts shape (still a standalone Skill 01 script):

| Beat | Job |
| --- | --- |
| 0–3 s | Face + claim. No logo sting. |
| Next | Stakes or dilemma, one pose change. |
| Body | One new visual or gesture per Tier C window (2–4 s). |
| Close | Payoff + signature segment. Loop only if the last line truly returns to the hook. |

Tier B long-form explainers keep 4–8 s visual progression. Build inside a shot (icons accumulate) instead of hard-cutting every sentence.

## Programmatic smooth motion (zero integer-pixel jitter)

Preferred stack: HTML + SVG + GSAP, or Canvas, with a deterministic clock.

Rules that keep v2.1 intact:

- Drive every frame from absolute time `t`. Do not accumulate `requestAnimationFrame` deltas for the export.
- Use float transforms (`translate`, `scale`, GSAP tweens). Do not snap camera or character positions to integer pixels each frame.
- Ease with `sine.inOut`, `power2.inOut`, or a short `back.out` on a pop. Avoid bounce spam and screen shake.
- If a slow Ken Burns on a still is required, render that still through [`../../../scripts/render_visuals.py`](../../../scripts/render_visuals.py) (8x supersampled `zoompan` or Pillow float-box `LANCZOS`).
- Composite HTML/SVG motion first. Burn subtitles **after** the picture is locked.
- Wait for `document.fonts.ready` before capture so the first frames are not fallback glyphs.
- One teaching action on screen at a time. Secondary idle (blink, breath) must stay small enough that `full_video_qa.py` does not read it as background jitter.

FK / SVG rig notes:

- Parent joints with `translate(joint) → rotate(angle)` so limbs stay attached.
- Animate named poses. Do not rebuild the skeleton every scene.
- Keep left/right continuity: if the host points screen-right in beat 3, beat 4 does not silently mirror the rig.

## Headless render

1. Serve the scene locally. Expose a seek function such as `window.seekToTime(t)` or `window.render(t)`.
2. Capture frames with Playwright / Chromium at the delivery size: `1920x1080` or `1080x1920`.
3. Encode with FFmpeg to H.264, `yuv420p`, `+faststart`. Mux the mixed soundtrack after picture lock.
4. Review a contact sheet of cue-word stills before the full render.
5. Run the Core QA path: [`../../../scripts/full_video_qa.py`](../../../scripts/full_video_qa.py) and [`../../../scripts/check_bilingual_srt.py`](../../../scripts/check_bilingual_srt.py).

For Shorts, also load [`../shorts-safe-zone-and-export-qa/SKILL.md`](../shorts-safe-zone-and-export-qa/SKILL.md) and raise hard-sub margins before burn-in.

## Flat explainer grammar (when the channel is diagram-first)

Use this when the video teaches a mechanism rather than a character gag:

- One idea per frame. Empty space is allowed.
- Chapter or lesson cards hold 3–5 s.
- Comparison: two columns, one divider, quantities shown literally.
- Case-study beats may shift palette for the story scene, then return to the locked look.
- Real screenshots stay honest. Do not animate a still as if a live backend click happened.
- Generated art may sit behind editable SVG labels. Put every word in the edit, never inside the generated image.

## Handoff

Deliver a picture-locked MP4 to Skill 04. Keep character, prop, and palette notes in the local IP Bible so the next episode reuses the same rig.
