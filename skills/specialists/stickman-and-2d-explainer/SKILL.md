# Specialist — Stickman and 2D Explainer (v3.1)

Load this module for **English stickman / science explainer** channels, and for any channel whose locked look is a reusable 2D character plus flat diagrams.

Core Skills `01`–`08` still run in order. This specialist adds character reuse, beat-synced staging, programmatic motion, Stickman Director v3.2 framing and audio, and outlier breakout mining. It does **not** relax zero-jitter, single-line hard-subs, dual ZH/EN CC, or the four hard gates.

Upstream methods distilled here:

- [i-amraj/free_stick_man_video_skill](https://github.com/i-amraj/free_stick_man_video_skill)
- [mdhassan91/explainer-director](https://github.com/mdhassan91/explainer-director)
- [lucasnotfound59/html-explainer-video](https://github.com/lucasnotfound59/html-explainer-video)
- Stickman Director v3.2 framing, prop continuity, mood audio, and contact-sheet QA from the v2.7 source pack
- Small-channel outlier mining from the v2.7 source pack

This repository does not vendor those trees.

## Quality-floor overrides (read first)

Third-party stickman kits often ask for continuous camera drift, karaoke gold captions, or 0.5 s promo cuts. This suite keeps the v2.5 floor:

| Incoming habit | Suite rule |
| --- | --- |
| Camera never sits still | Motion is allowed only when it stays smooth. Prefer a `static` / `hold` over jitter. Never use raw-resolution `zoompan` or integer `crop()`. |
| Word-level karaoke / gold highlight / 3–4 word dynamic captions | Tier B/C burn **single-line** primary-language hard-subs after picture lock. No stacked karaoke lines. |
| Visual change every 0.5–1 s on a promo, or shots under 0.35 s | Shorts stay Tier C: change every 2–4 s, single-shot minimum **1.5–2.0 s**. |
| Wait for a human to approve each gate | This suite self-QAs and self-schedules on T-1 after the four hard gates PASS. |
| Remotion as the default renderer | Remotion is optional and **not** unrestricted MIT. Prefer HTML/SVG + GSAP or the suite CLIs. See [`../../../docs/verified-open-source-engines.md`](../../../docs/verified-open-source-engines.md). |
| Camera shake / snap-zoom that jitters | Prefer a `static` / `hold` over shake. Motion must stay smooth. |
| Mix locked only to −14 LUFS | Suite window stays **−14 to −18 LUFS**. Stickman mixes may aim at −14 inside that window. |
| Write a voice API key into a local key file or embed it in HTML | Forbidden. Use Skill 02 (`edge-tts` or `kokoro-tts`). Never store or ship a key in a deliverable. |

Stylized stick figures do **not** require the YouTube Altered / Synthetic disclosure box. Record `not required` after the check. A realistic synthetic face still requires the box.

## Look lock

Lock one character sheet in the channel-local `IP_BIBLE.md` and reuse it:

- Head shape, stroke color, stroke width, and fill stay constant across episodes.
- Round caps and round joins on every limb.
- Expression set: idle, point, think, shock, shrug. Change expression on the spoken beat, not at random.
- Props are a closed library (card, chart, door, coin, pointer). Recolor to the IP palette (2 primary + 1 accent). Do not redraw a new mascot each video.
- Backgrounds may be procedural SVG or flat color fields. Keep one look per channel. Stage a new gag, prop, or diagram for the spoken beat. Do not stamp one HUD, headline box, or fake chart onto every cut. Flat color fields are staging, not a >10s text-swap title-card opening.

A new character design is a Module 07 experiment: one variable, 30-second preview on the full pipeline, then 48–72h promote or rollback.

## Outlier breakout mining (before the next script)

Use this when the channel needs a new topic or a stuck series needs a structural reset. Extract patterns. Never copy a hit video.

1. Lock one genre, one target viewer, and one series look in the local IP Bible before research.
2. Collect candidate videos from public search. Record title, views, subscriber count, publish date, and channel. If a number cannot be read, write **unknown** and drop that candidate from ratio ranking. Never invent a missing count.
3. Treat a video as an outlier candidate only when **all** of these hold, unless a recorded reason adjusts a threshold for a very small genre:
   - channel subscribers ≤ 5,000
   - views ≥ 50,000
   - views / subscribers ≥ 3
   - views / channel median views ≥ 3
   - published within 30 days
4. Re-open the top candidates on the video and channel pages and recompute both ratios. Watch for dropped digits. A table built from search snippets alone is not verified.
5. Compare each outlier with a **weak video from the same channel**. Record what differs in the first seconds, structure, countable beats, and ending. Same-channel contrast isolates the pattern from channel fame.
6. Trust a pattern only when it appears across several channels. Exclude one-time news spikes.
7. Turn the pattern into original ideas by changing the topic, the question, the development, and the ending. Score ideas on viewer pain, title strength, stickman feasibility, and fit with the IP Bible. Produce the top one or two.

A day with no candidate is a valid result. Do not force a weak outlier into the next script. Log patterns, never channel handles or URLs, in this repository.

## Stickman Director v3.2

Apply these staging rules on every stickman Short and on character-led explainer beats.

### Centered shot-reverse-shot framing

- Two-character scenes center the **active speaker**. Do not leave a character clipped on a screen edge.
- Use a centered two-shot when both characters share the beat.
- Reverse the shot when the speaker changes. Keep left/right continuity unless the cut is an intentional reverse.
- Faces and key props sit inside the Shorts safe box when the export is 9:16. Load [`../shorts-safe-zone-and-export-qa/SKILL.md`](../shorts-safe-zone-and-export-qa/SKILL.md).

### Prop continuity

Every physical prop named in the narration must appear on screen in that beat and stay consistent afterward. A mentioned laptop, clock, coin, door, or note that never spawns is a failed shot. Recolor props to the IP palette. Do not invent a new mascot to hold the prop.

### Mood BGM, diegetic SFX, and pre-punchline silence

- Pick copyright-free BGM by mood (curious, tense, twist, or brief silence). Do not loop one static bed across every episode.
- When a prop makes a sound the viewer should hear, duck BGM and fire a short diegetic SFX. Keep the mix inside **−14 to −18 LUFS**.
- Leave a short beat of silence (**about 0.5–0.9 s**) immediately before the final punchline, then land the twist. The silence is a designed pause, not a missing tail. Narration tails still keep ≥ 0.3 s.

### Contact-sheet preview gate

Before the full render, export a frame-0 hero still and a contact sheet of cue-word stills. Inspect both:

- Frame 0 reads without sound.
- Active speaker is centered. No character or prop is clipped.
- Every mentioned prop is visible on its beat.
- Captions stay single-line, below faces, and inside the safe box.
- Contrast stays crisp. No blown-out bloom on a bright set.

Fix framing and re-preview. Do not start the full render on a failed contact sheet.

### Frozen / black frame check

After the full render, probe the file and scan for unintended freezes and black frames:

```bash
ffprobe -v quiet -print_format json -show_format -show_streams final.mp4
ffmpeg -i final.mp4 -vf "freezedetect=n=-60dB:d=0.4,blackdetect=d=0.1" -an -f null -
```

A designed punchline silence may hold the picture. An accidental freeze, a black open longer than 0.25 s, or a black gap mid-video fails. Rebuild the defective shot. Do not patch it over in the edit.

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

1. Start from [`../../../templates/html_scene.template.html`](../../../templates/html_scene.template.html) or a channel-local SVG rig. Expose `window.seekToTime(t)` or `window.render(t)` and set `window.SCENE_DURATION`.
2. Render with [`../../../scripts/render_html_scene.py`](../../../scripts/render_html_scene.py) at 30fps and the delivery size: `1920x1080` or `1080x1920`.
3. The helper encodes H.264, `yuv420p`, `+faststart`. Mux the mixed soundtrack after picture lock.
4. Review the contact-sheet preview gate above before the full render.
5. Run the frozen / black frame check, then the Core QA path: [`../../../scripts/full_video_qa.py`](../../../scripts/full_video_qa.py) and [`../../../scripts/check_bilingual_srt.py`](../../../scripts/check_bilingual_srt.py).

Stickman channels should treat programmatic HTML/SVG acting as the default original-picture path for character beats. Restyle poses, props, and diagrams for the spoken gag. Do not stamp one identical scene file across episodes.

For Shorts, also load [`../shorts-safe-zone-and-export-qa/SKILL.md`](../shorts-safe-zone-and-export-qa/SKILL.md) and [`../shorts-hooks-and-muse-os/SKILL.md`](../shorts-hooks-and-muse-os/SKILL.md), and raise hard-sub margins before burn-in. What-If science Shorts also load [`../documentary-and-whatif-explainer/SKILL.md`](../documentary-and-whatif-explainer/SKILL.md) for the Claim Ledger.

## Flat explainer grammar (when the channel is diagram-first)

Use this when the video teaches a mechanism rather than a character gag:

- One idea per frame. Empty space is allowed.
- Chapter or lesson cards hold 3–5 s.
- Comparison: two columns, one divider, quantities shown literally.
- Case-study beats may shift palette for the story scene, then return to the locked look.
- Real screenshots stay honest. Do not animate a still as if a live backend click happened.
- Generated art may sit behind editable SVG labels. Put every word in the edit, never inside the generated image.

## Handoff

Deliver a picture-locked MP4 to Skill 04. Keep character, prop, palette, and outlier-pattern notes in the local IP Bible so the next episode reuses the same rig.
