# 01 — Script and Pacing (v2.8)

First production stage. Output a locked `script.json` before any voice or picture work.

Consult [`../08-personal-ip-and-anti-template/SKILL.md`](../08-personal-ip-and-anti-template/SKILL.md) before drafting. Confirm the channel’s local `IP_BIBLE.md`, keep the 20% fingerprint, and rotate the 80% blueprint.

## Three pacing tiers

Pacing is **not** one-size-fits-all. Set `channel_tier` from the channel type.

### Tier A — Slow / Sleep & Ambient
- Typical length: 2–3 hours or longer of continuous narration.
- Visuals: low-brightness, calm, slow subtle motion or crossfades every tens of seconds or at chapter boundaries.
- Forbidden: 2–3 second rapid cuts; distracting burned-in subtitles by default.

### Tier B — Medium / Business, Finance & Educational Explainer
- Typical length: 8–20 minutes.
- Visual progression every **4–8 seconds**.
- Prefer pictures that match the spoken beat: reconstructions, maps, verified charts, documents, comparisons, or callouts.
- Show a chart or timeline only when it plots real verified data from the narration.
- Goal: clarity and logic. Layout stays free; cookie-cutter slides do not.

### Tier C — Fast / Commentary, Recaps & All Shorts
- Visual change every **2–4 seconds**.
- Tools: freeze-frames with yellow highlight/zoom callout boxes, short muted clips, side-by-side comparisons, progressive infographics.
- Shorts single-shot minimum duration is **1.5–2.0 seconds**. Do not plan 0.4–0.8s micro-cuts or sudden framing/zoom jumps on the same image.
- Prefer `static` / `hold` over jittery Ken Burns when stillness reads cleaner.
- **Every Short uses Tier C**, including Shorts from a Tier A or Tier B channel.

## Personal IP, seeds, and blueprint rotation

Do not draft until these Module 08 gates are written down:

1. Local `IP_BIBLE.md` exists and the 20% fingerprint is locked: host persona, stance, opening tone, catchphrases. Ban generic neutral “AI assistant” tone.
2. Pick 1 real viewer comment or question from previous videos and plan where it enters this episode.
3. Choose a narrative blueprint `A`, `B`, `C`, or `D` from the IP Bible. Never reuse the previous video’s blueprint, hook type, or opening visual rhythm.
4. Write the **Pre-Script 3 Non-Generic Seeds** before any script lines:
   - **(a)** 1 clear editorial stance / counter-intuitive insight
   - **(b)** 1 concrete contrast / number / rare detail
   - **(c)** 1 real-world takeaway or viewer-comment tie-in

Ban pure Wikipedia summaries and straight plot retellings.

Default blueprints:

| Code | Blueprint |
| --- | --- |
| **A** | Cold-Open Mystery / Reverse Chronology |
| **B** | Head-to-Head Contrast / Versus |
| **C** | Turning-Point Timeline Anatomy |
| **D** | Myth-Busting / Hidden Mistake Breakdown |

Assemble modular visual bricks (data card, split-screen compare, map/timeline, primary clip/illustration) inside the chosen blueprint. Keep the channel’s proprietary signature segment.

## First-30s retention hook

The opening 30 seconds must earn the next minute:

1. State a concrete claim, contrast, or unanswered question in the first sentence.
2. Show the matching visual immediately (thumbnail language, not a logo sting). Real scene art, custom illustration, or documentary imagery must appear within the first 3 seconds. Do not open with more than 10 seconds of plain solid-color text-swap title cards.
3. Promise the payoff without dumping the whole conclusion.
4. Avoid throat-clearing, channel intros, and “in this video I will…”.
5. Use the locked host opening tone. Do not open in interchangeable explainer-bot voice.
6. Rotate hook type and opening visual rhythm versus the previous video.

A new hook shape or opening structure is a Module 07 experiment. Cite a same-niche retention pattern, change only that one variable, and follow [`../07-creative-evolution/SKILL.md`](../07-creative-evolution/SKILL.md). The experiment still obeys the No-Repeat Rotation Rule.

## Script Line-Out Test (劃線測試)

After drafting, mentally strike out every generic sentence any competitor in the niche could say. At least **30%** of the script must remain uniquely tied to this channel’s persona, angle, breakdown, or proprietary framework.

Paraphrasing or synonym-swapping generic text does **not** pass. Semantic similarity detects meaning, not just words.

If uniqueness is under 30%, rewrite. Do not start voice generation.

## Standalone Shorts rule

A Short is a complete piece with its own hook, body, and close.

- Write a dedicated Short script.
- Never lazily clip a Short out of a long-form timeline.
- Keep 9:16, ≤ 60 seconds, and Tier C pacing.
- A 1–3s visual or meme hook is allowed, then return to freeze-frames and narrative voiceover.
- Shorts still need the 3 seeds, the Line-Out Test, a rotated blueprint, and the comment-loop rule.

## Canonical `script.json` schema

```json
{
  "channel_tier": "B",
  "aspect_ratio": "16:9",
  "language": "en",
  "title_working": "Working title",
  "blueprint": "A",
  "hook_type": "cold-open-mystery",
  "opening_visual_rhythm": "single-subject-then-card",
  "seeds": {
    "stance": "Editorial stance or counter-intuitive insight.",
    "contrast": "Concrete contrast, number, or rare detail.",
    "takeaway": "Real-world takeaway or viewer-comment tie-in."
  },
  "line_out_uniqueness_pct": 30,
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
| `blueprint` | `"A"`, `"B"`, `"C"`, or `"D"`; must differ from the previous video |
| `hook_type` | This video’s hook type; must differ from the previous video |
| `opening_visual_rhythm` | This video’s opening visual rhythm; must differ from the previous video |
| `seeds.stance` / `seeds.contrast` / `seeds.takeaway` | The Pre-Script 3 Non-Generic Seeds |
| `line_out_uniqueness_pct` | Line-Out Test result; must be `>= 30` |
| `segments[].narration` | Exact spoken text |
| `segments[].visual_type` | `kenburns`, `static`, `hold`, `callout`, `sidebyside`, `card`, `stock`, `clip`, `chapter` |
| `segments[].asset` | Relative asset path or stock query. The picture must depict the person, place, object, era, or metaphor in `narration`. |
| `segments[].callout` | On-screen highlight text, or empty |
| `segments[].duration_hint` | Seconds; must respect the tier cadence |

`duration_hint` is a planning hint. Final timings come from the mixed voiceover, never from leftover hardcoded offsets.

## Handoff

Pass `script.json` to [`../02-voice-and-audio/SKILL.md`](../02-voice-and-audio/SKILL.md). Do not start TTS until the tier, hook, Shorts-standalone rule, Pre-Script 3 Seeds, Line-Out Test ≥ 30%, and Blueprint Rotation (`A/B/C/D`) are satisfied.
