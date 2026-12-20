# 02 — Voice and Audio (v2.8)

Second stage. Turn `script.json` narration into a mixed soundtrack.

Do not start this stage until Skill 01 has passed the Pre-Script 3 Seeds, the Line-Out Test (≥ 30%), and Blueprint Rotation. See [`../08-personal-ip-and-anti-template/SKILL.md`](../08-personal-ip-and-anti-template/SKILL.md).

## Expressive narrative voiceover

Use a voice that sounds like a person telling a story: natural emotion, emphasis, and pauses. Match the locked host persona, stance, and opening tone in the channel’s local `IP_BIBLE.md`. Reject a generic neutral “AI assistant” read. Keep the pipeline at zero spend: pair any paid-model temptation with the public `AI-` free-quota skill, and stay on `edge-tts` or `kokoro-tts`.

Supported engines:

- `edge-tts` for online neural voices. Pick a voice that matches language and tone; do not default to the flattest newsreader.
- `kokoro-tts` as the local offline fallback when online TTS fails (SSL, proxy, or auth). The fallback must still pass the emotion check.

Reject a take that is monotone, rushed, or missing sentence-final air. Leave ≥ 0.3 seconds after each segment. Do not fade out the last syllable.

## Copyright-free BGM only

- Use verified copyright-free or commercially licensed beds (for example CC-BY with attribution, platform audio libraries, or a cleared free-commercial catalog).
- **Never** use copyrighted original movie, trailer, show, or commercial soundtrack music.
- Keep BGM under the voice. The mix script ducks music automatically.

## Loudness

Target integrated loudness **−14 to −18 LUFS**. Default mix target is **−16 LUFS**.

## Auto-ducking and original clip audio

- Duck BGM under narration with FFmpeg `sidechaincompress`.
- Original clip audio is **muted by default**.
- Exception: a 2–3 second punchline or meme sting, at most 1–2 times per video, then immediately return to narration.
- Shorts may use a 1–3 second hook sting, then the same mute rule.
- Keep the channel’s 1-second sonic signature copyright-free and inside the loudness window.

## `scripts/mix_audio.py`

Requires `ffmpeg` and `ffprobe`.

```bash
python3 scripts/mix_audio.py \
  --narration narration.wav \
  --bgm bed.wav \
  --out mix.wav \
  --lufs -16
```

Behavior:

1. Loop or trim BGM to the narration duration (narration length wins; the last line is not cut).
2. Sidechain-compress BGM against the narration.
3. Two-pass `loudnorm` to the requested LUFS (`--lufs` must stay in −14 to −18).
4. Write WAV or AAC depending on `--out` extension.

Useful flags: `--bgm-volume`, `--duck-threshold`, `--duck-ratio`, `--true-peak`, `--sample-rate`.

If online TTS is down, regenerate narration with `kokoro-tts`, then re-run the same mix command. Do not hand-mix with unverified one-off ffmpeg snippets.

## Handoff

Deliver `mix.wav` (or equivalent) plus the narration stem to [`../03-visual-and-editing/SKILL.md`](../03-visual-and-editing/SKILL.md).
