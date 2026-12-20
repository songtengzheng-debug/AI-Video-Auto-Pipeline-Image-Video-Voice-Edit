# Specialist — Chinese Audio-First Narration (v3.1)

Load this module for **Chinese current-affairs, knowledge, anime, and movie-commentary** channels, and for any Chinese-language Business / Brand documentary.

Core Skills `01`–`08` still run in order. This specialist adds audio-first timeline construction, a single-source script for voiceover and captions, clause-based Chinese caption splitting, a pronunciation/duration preflight, and a 9-beat commentary / anime-theory retention arc. It does **not** relax zero-jitter, single-line hard-subs, dual ZH/EN CC, or the four hard gates.

Upstream methods distilled here: Chinese narrated-video audio-first pipeline and 9-beat viral theory structure from the v2.7 source pack. This repository does not vendor those trees.

## Quality-floor overrides (read first)

| Incoming habit | Suite rule |
| --- | --- |
| Karaoke captions, word-by-word gold highlight | Forbidden. Skill 04 burns **single-line** `zh-Hant` hard-subs after picture lock. |
| Caption groups of 2 characters because of word-density splitting | Split by **natural punctuation / meaning clause**. A cue must be readable in one glance. |
| Guess scene times from the script | Measure the real voiceover first. Lock scene timings to audio. |
| Simplified punctuation on a Traditional channel | Keep Traditional characters and Traditional punctuation on `zh-Hant` channels. |
| Wait for a human to approve the voice | This suite self-QAs and self-schedules on T-1 after the four hard gates PASS. |

## Single-source script

Keep one locked narration file as the source of truth for **both** TTS and captions. Changing a spoken line means regenerating voice **and** captions from that same file. Do not maintain a second caption draft that can drift.

Write for the ear:

- One idea per sentence. Prefer short clauses separated by `，` `。` `？` `！` `；` `、`.
- On-screen cards carry short labels, keywords, or formulas. Do not print the full narration on the picture; the hard-sub already shows it.
- Humanize with [`../humanize-writing-zh-en/SKILL.md`](../humanize-writing-zh-en/SKILL.md) (**ZH section**) before the Line-Out Test.

## Audio-first timeline

1. Lock `script.json` and the single-source narration.
2. Generate the voiceover in the IP Bible persona (`edge-tts` or `kokoro-tts`).
3. Measure every file with `ffprobe`. The measured duration is the scene duration. Never guess timing from character count.
4. Mix with [`../../../scripts/mix_audio.py`](../../../scripts/mix_audio.py) and pass `--bed-out bgm_sfx_only.wav`. Target **−14 to −18 LUFS**.
5. Cut picture to the mixed soundtrack. A line that runs long loses words. It does not get sped up. A short line may take one consequence sentence. It does not stretch animation over dead air.
6. Align words from the **final mix**, then burn subtitles after picture lock.

Keep ≥ 0.3 s of natural tail after each narration segment. Do not let `-shortest` or a fade-out eat the last syllable.

## Clause-based Chinese caption splitting

Split Chinese captions by **natural punctuation or meaning clause**. Never break mid-word. Never chop at a fixed character count that leaves a stranded particle or a split proper noun.

Rules:

- Prefer a break at `。` `？` `！` `；` then `，` `、`.
- Keep a name, number, and its unit on the same cue when they fit.
- Skill 04 still caps CJK hard-sub cues at **≤ 16 characters**, single line. If a clause is longer than 16 characters, split at the next natural sub-clause, not at character 16 mid-word.
- Dual `.srt` tracks still keep 1:1 cue counts. Translate cue-for-cue after the Chinese split is locked. Do not retime the English track.
- Shorts still apply the safe-zone ASS override before burn-in.

A caption that cannot be read in one breath is a splitting failure, even if the character count is legal.

## Preflight pronunciation and duration check

Before picture build, run a short preflight on the generated voiceover:

- Listen for, or ASR-check, high-risk polyphones and easy misreads (`行`, `長`, `重`, `調`, `還`, `得`, `為`). Rewrite the script to an unambiguous synonym when TTS is likely to miss.
- Confirm each scene’s measured duration matches the shot list within a small tail. A mismatch is a retime, not a guessed offset.
- Confirm the first spoken word starts promptly. Confirm the last line is intact.
- If online TTS fails, switch to local `kokoro-tts` and re-run the same preflight.

Do not start the full render while a misread or a duration mismatch is still open.

## 9-beat commentary / anime-theory retention arc

Use this arc for Chinese commentary, anime theory, and movie commentary. It sits **inside** the rotated Skill 08 blueprint. It does not replace blueprint rotation.

| Beat | Job |
| --- | --- |
| **1. High-energy hook** | Concrete claim, contrast, or unanswered question in the first sentence. Matching visual immediately. |
| **2. Stake** | Why this theory, episode, or news beat matters to this audience. |
| **3. Accepted reading** | The common take, stated fairly in one or two lines. |
| **4. First evidence** | One scene, clip, line, or filing that the accepted reading cannot explain. |
| **5. Escalation** | A second piece of evidence that raises the cost of being wrong. |
| **6. Complication** | The strongest counter-read. Do not strawman it. |
| **7. Twist** | The host’s evidenced turn. Promise from the hook starts to pay. |
| **8. Payoff** | Deliver exactly what the hook promised. Show the result. |
| **9. Landing** | Signature segment, comment-loop question, or loop back to the opening line. No empty wrap-up. |

Join beats with contrast or consequence. A beat that only says “and then” can be cut. Copyrighted anime or movie inserts stay 1–3 seconds, muted, and never loop.

## Handoff

Pass the measured timeline, the clause-split primary cues, and the picture-locked MP4 to Skill 04. Continue Skill 05 only after the pronunciation/duration preflight is clean and both `.srt` tracks exist.
