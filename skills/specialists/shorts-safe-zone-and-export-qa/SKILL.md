# Specialist — Shorts Safe Zone and Export QA (v2.6)

Load this module for **every Short and every 9:16 export**. Also run the long-form preflight section before Skill 05 on 16:9 masters.

Core Skills `04`–`06` still own alignment, bilingual CC, and upload. This specialist adds platform UI margins and delivery preflight so hard-subs stay readable on a phone.

Upstream methods distilled here:

- [Shk2005/motion-preflight-qa](https://github.com/Shk2005/motion-preflight-qa)
- [tofuurem/reel-studio-skill](https://github.com/tofuurem/reel-studio-skill)

Google’s published vertical-ad safe-zone figures are the cautious reference for YouTube Shorts overlays: [About video ad specs](https://support.google.com/google-ads/answer/13547298) and [vertical video safe zones](https://support.google.com/google-ads/answer/9128498). YouTube does not publish a separate organic-only diagram; ads and ordinary Shorts share the same title block and action rail.

## Why Shorts need a raised subtitle band

[`../../../scripts/align_and_burn_subs.py`](../../../scripts/align_and_burn_subs.py) currently writes 9:16 ASS with `MarginV = 72`, `MarginL = 80`, `MarginR = 80`. On a `1080x1920` Short, 72 px from the bottom sits inside YouTube’s title / description / sound row. The right-side like / comment / share / remix rail also covers the default right margin. Skill 04 stays unchanged; **this specialist requires a Shorts ASS override before burn-in**.

YouTube CC, when the viewer turns captions on, also draws in the lower player. Burned-in hard-subs must sit **above** that overlay and above the title bar, still single-line, still primary language only.

## Exact 9:16 safe-zone margins (`1080x1920`)

Use the **cautious Shorts box** for every burned-in line, hook title, data card, and CTA. Scale the same percentages if the export is `720x1280`.

| Edge | Keep clear | Pixels on 1080×1920 | What covers it |
| --- | --- | --- | --- |
| Top | 15% | **288 px** | Search, menu, and player icons |
| Bottom | 35% | **672 px** | Channel row, title, description, sound, progress, and the usual CC band |
| Left | 4.4% | **48 px** | Screen edge |
| Right | 17.8% | **192 px** | Like, comment, share, remix rail |

Safe title box: `x 48–888`, `y 288–1248` (`840 × 960`). The safe-box center is `x 468`, slightly left of frame center, because the right rail is wider than the left edge.

Hard-sub placement on `1080x1920`:

- Last subtitle pixel stays at or above **y = 1248**.
- With the suite’s 64 px Shorts type plus outline, set ASS `MarginV` to **672**.
- Set `MarginL` to **64** and `MarginR` to **192** so a 42-character Latin line or 16-character CJK line cannot run under the action rail.
- Keep `Alignment = 2` (bottom-center) and `WrapStyle: 0`. Never `WrapStyle: 2`.
- Do not stack a second language on screen.

If a proof frame still shows the hard-sub touching the title block or the right rail, raise `MarginV` further. Do not lower it back toward 72.

### Organic measured box (looser, not the delivery default)

Some 2026 player measurements put ordinary Shorts chrome nearer top 230 px, bottom 384 px, left 54 px, right 162 px. Those numbers are useful as a second check. Delivery still uses the cautious 288 / 672 / 48 / 192 box so a longer title, a CC overlay, or a slightly different phone chrome cannot cover the spoken line.

### Cross-post note

If the same 9:16 file is also cut for Reels or TikTok, keep the stricter edge of each platform. A practical union is top 269 px, bottom 461 px, left 65 px, right 184 px. YouTube Shorts delivery in this suite still uses the 672 px bottom because the Shorts title/description block is the taller hazard.

## Shorts ASS override (required)

1. Align and write ASS + primary `.srt` with `scripts/align_and_burn_subs.py`. Do **not** pass `--out` yet.
2. Edit the generated ASS `Style:` line. For `PlayResX=1080`, `PlayResY=1920`, the margin fields are `MarginL, MarginR, MarginV`. Set them to `64,192,672`.
3. Confirm every Dialogue line is still single-line.
4. Burn with `--burn-only`.
5. Spot-check start / mid / end frames: hard-sub fully visible, above the title bar, left of the action rail, not colliding with a YouTube CC mock overlay in the bottom 672 px.

Example Style fragment after the override:

```text
Style: Default,Noto Sans TC,64,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,3,0,2,64,192,672,1
```

Font name may differ. Margin values must not.

## Layout rules that keep Shorts readable

- Faces and key props sit slightly left of center, inside the safe box.
- Hook text lives near the top of the safe box (`y ≈ 300–450`), not under the top icons.
- Source labels stay small and outside the subtitle band.
- Cards and charts stay inside `x 48–888` and `y 288–1248`.
- Graphics never cover the hard-sub. Captions never fight a card.
- Shorts remain Tier C, standalone scripts, 1.5–2.0 s minimum shots.
- Native 9:16 render. Do not crop a 16:9 master and hope the type survives.

## Export preflight (Shorts and long-form)

Run these checks on the finished file before Skill 05’s four hard gates. They add delivery hygiene. They do not replace `full_video_qa.py`.

1. **Container:** MP4, H.264, `yuv420p`. `yuv444p` or 10-bit can play as a black screen on some phones and desktop players.
2. **Faststart:** `moov` before `mdat` (`-movflags +faststart`).
3. **Aspect:** `1080x1920` for Shorts, `1920x1080` for long-form, unless the channel locked another delivery size.
4. **Frame rate:** constant 24, 30, or 60. Flag variable frame rate.
5. **Hook:** no dead black open longer than 0.25 s. No unexpected black gap mid-video.
6. **Loudness:** integrated loudness stays inside the suite window **−14 to −18 LUFS**. True peak at or below **−1.0 dBTP**.
7. **Duration:** Shorts stay within the channel’s Shorts length. Picture length matches the mix. The last syllable is not cut.
8. **Safe zone:** 6-frame contact sheet (open, hook, mid, card, last line, end). Hard-sub and key type stay inside the safe box.
9. **Full decode:** `ffmpeg` decode completes. Spot-check that the last spoken line is intact.

Long-form 16:9 preflight:

- Keep type and hard-subs out of the bottom ~14% so the progress scrubber and optional YouTube CC do not cover them.
- Skill 04 default `MarginV = 160` on 16:9 is the starting point. Raise it if a proof frame shows a collision.
- Dual `.srt` upload is still mandatory. Burned-in type is primary language only.

## What this specialist must not do

- Do not switch Shorts to karaoke, stacked bilingual hard-subs, or optional captions.
- Do not skip `full_video_qa.py` because a contact sheet “looks fine.”
- Do not publish because a preflight checklist passed while Copyright or CC upload is still open.
- Do not copy a third-party Remotion caption style that highlights every word in gold.

## Handoff

After the Shorts ASS override, burn-in, and preflight, continue Skill 05. Gate 1 still requires `full_video_qa.py` from `0:00` to the end, including jitter/flicker and bilingual SRT flags.
