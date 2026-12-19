# 01 — Script and Pacing (v2.3)

First production stage. Output a locked `script.json` before any voice or picture work.

## Three pacing tiers

Pacing is **not** one-size-fits-all. Set `channel_tier` from the channel type.

### Tier A — Slow / Sleep & Ambient
- Typical length: 2–3 hours or longer of continuous narration.
- Visuals: low-brightness, calm, slow subtle motion or crossfades every tens of seconds or at chapter boundaries.
- Forbidden: 2–3 second rapid cuts; distracting burned-in subtitles by default.

### Tier B — Medium / Business, Finance & Educational Explainer
- Typical length: 8–20 minutes.
- Visual progression every **4–8 seconds**.
- Prefer timelines, charts, brand/data comparisons, official or news screenshots, and key callouts.
- Goal: clarity and logic.

### Tier C — Fast / Commentary, Recaps & All Shorts
- Visual change every **2–4 seconds**.
- Tools: freeze-frames with yellow highlight/zoom callout boxes, short muted clips, side-by-side comparisons, progressive infographics.
- Shorts single-shot minimum duration is **1.5–2.0 seconds**. Do not plan 0.4–0.8s micro-cuts or sudden framing/zoom jumps on the same image.
- Prefer `static` / `hold` over jittery Ken Burns when stillness reads cleaner.
- **Every Short uses Tier C**, including Shorts from a Tier A or Tier B channel.

## First-30s retention hook

The opening 30 seconds must earn the next minute:

1. State a concrete claim, contrast, or unanswered question in the first sentence.
2. Show the matching visual immediately (thumbnail language, not a logo sting).
3. Promise the payoff without dumping the whole conclusion.
4. Avoid throat-clearing, channel intros, and “in this video I will…”.

A new hook shape or opening structure is a Module 07 experiment. Cite a same-niche retention pattern, change only that one variable, and follow [`../07-creative-evolution/SKILL.md`](../07-creative-evolution/SKILL.md).

## Standalone Shorts rule

A Short is a complete piece with its own hook, body, and close.

- Write a dedicated Short script.
- Never lazily clip a Short out of a long-form timeline.
- Keep 9:16, ≤ 60 seconds, and Tier C pacing.
- A 1–3s visual or meme hook is allowed, then return to freeze-frames and narrative voiceover.

## Canonical `script.json` schema

```json
{
  "channel_tier": "B",
  "aspect_ratio": "16:9",
  "language": "en",
  "title_working": "Working title",
  "segments": [
    {
      "id": "s01",
      "narration": "Spoken line for this beat.",
      "visual_type": "kenburns",
      "asset": "assets/still_01.jpg",
      "callout": "Key figure or label",
      "duration_hint": 6.0
    }
  ]
}
```

Required fields:

| Field | Meaning |
| --- | --- |
| `channel_tier` | `"A"`, `"B"`, or `"C"` |
| `aspect_ratio` | `"16:9"` long-form, `"9:16"` Shorts |
| `language` | Channel primary language: `"en"` or `"zh-Hant"` (`"zh"` is treated as Traditional Chinese). Skill 04 still emits both `zh-Hant` and `en` CC tracks. |
| `segments[].narration` | Exact spoken text |
| `segments[].visual_type` | `kenburns`, `static`, `hold`, `callout`, `sidebyside`, `card`, `stock`, `clip`, `chapter` |
| `segments[].asset` | Relative asset path or stock query |
| `segments[].callout` | On-screen highlight text, or empty |
| `segments[].duration_hint` | Seconds; must respect the tier cadence |

`duration_hint` is a planning hint. Final timings come from the mixed voiceover, never from leftover hardcoded offsets.

## Handoff

Pass `script.json` to [`../02-voice-and-audio/SKILL.md`](../02-voice-and-audio/SKILL.md). Do not start TTS until the tier, hook, and Shorts-standalone rule are satisfied.
