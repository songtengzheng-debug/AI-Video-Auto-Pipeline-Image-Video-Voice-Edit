#!/usr/bin/env python3
"""Generate single-line ASS subtitles and hard-burn them with FFmpeg.

Original MIT-compatible implementation for the YT- v2.3 skill suite.

Alignment sources:
  * faster-whisper word timestamps from 20-second WAV chunks (vad_filter=False)
  * existing JSON or SRT cues via --from-cues (no Whisper weights required)

ASS rules:
  * explicit PlayResX / PlayResY
  * WrapStyle: 0  (smart wrapping enabled)
  * NEVER WrapStyle: 2 — that value disables wrapping and causes overflow
  * explicit single-line max-character splitting for CJK and Latin text

Pass --srt to export the aligned primary-language SubRip file used as the
YouTube CC source. Translate that file cue-for-cue into the secondary language
without changing timestamps.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
import wave
from dataclasses import dataclass
from pathlib import Path

import pysubs2


WRAP_STYLE_SMART = "0"
FORBIDDEN_WRAP_STYLE = "2"
DEFAULT_MIN_DURATION = 0.60
DEFAULT_MAX_CJK = 16
DEFAULT_MAX_LATIN = 42


@dataclass
class Cue:
    start: float
    end: float
    text: str


def die(message: str, code: int = 1) -> None:
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(code)


def require_bin(name: str) -> None:
    if not shutil.which(name):
        die(f"{name} not found on PATH")


def run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout or "").strip()
        die(f"command failed ({proc.returncode}): {' '.join(cmd)}\n{detail}")
    return proc


def probe_video_size(path: Path) -> tuple[int, int, float]:
    proc = run(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=width,height",
            "-show_entries",
            "format=duration",
            "-of",
            "json",
            str(path),
        ]
    )
    data = json.loads(proc.stdout)
    stream = data["streams"][0]
    duration = float(data["format"]["duration"])
    return int(stream["width"]), int(stream["height"]), duration


def is_cjk_char(char: str) -> bool:
    code = ord(char)
    return (
        0x4E00 <= code <= 0x9FFF
        or 0x3400 <= code <= 0x4DBF
        or 0x3040 <= code <= 0x30FF
        or 0xAC00 <= code <= 0xD7AF
        or 0xF900 <= code <= 0xFAFF
    )


def visual_units(text: str) -> float:
    units = 0.0
    for char in text:
        if char.isspace():
            units += 0.5
        elif is_cjk_char(char):
            units += 1.0
        else:
            units += 0.55
    return units


def contains_cjk(text: str) -> bool:
    return any(is_cjk_char(char) for char in text)


def split_single_line(text: str, max_cjk: int, max_latin: int) -> list[str]:
    cleaned = re.sub(r"\s+", " ", text.replace("\n", " ").replace("\\N", " ")).strip()
    if not cleaned:
        return []
    limit = float(max_cjk if contains_cjk(cleaned) else max_latin)
    if visual_units(cleaned) <= limit and "\n" not in text:
        return [cleaned]

    pieces: list[str] = []
    if contains_cjk(cleaned):
        buf = ""
        for char in cleaned:
            trial = buf + char
            if buf and visual_units(trial) > limit:
                pieces.append(buf.strip())
                buf = char
            else:
                buf = trial
        if buf.strip():
            pieces.append(buf.strip())
        return [p for p in pieces if p]

    words = cleaned.split(" ")
    buf = ""
    for word in words:
        trial = word if not buf else f"{buf} {word}"
        if buf and visual_units(trial) > limit:
            pieces.append(buf)
            buf = word
        else:
            buf = trial
        while visual_units(buf) > limit and len(buf) > 1:
            cut = max(1, int(limit / 0.55))
            pieces.append(buf[:cut])
            buf = buf[cut:]
    if buf:
        pieces.append(buf)
    return [p for p in pieces if p]


def expand_cues(
    cues: list[Cue],
    *,
    max_cjk: int,
    max_latin: int,
    min_duration: float,
) -> list[Cue]:
    expanded: list[Cue] = []
    for cue in cues:
        parts = split_single_line(cue.text, max_cjk=max_cjk, max_latin=max_latin)
        if not parts:
            continue
        start = max(0.0, cue.start)
        end = max(start + min_duration, cue.end)
        span = end - start
        weights = [max(visual_units(part), 1.0) for part in parts]
        total = sum(weights)
        cursor = start
        for index, part in enumerate(parts):
            part_dur = span * (weights[index] / total)
            part_end = end if index == len(parts) - 1 else cursor + part_dur
            if part_end - cursor < min_duration:
                part_end = cursor + min_duration
            expanded.append(Cue(start=cursor, end=part_end, text=part))
            cursor = part_end
    return enforce_timing(expanded, min_duration=min_duration)


def enforce_timing(cues: list[Cue], *, min_duration: float) -> list[Cue]:
    if not cues:
        return []
    ordered = sorted(cues, key=lambda c: (c.start, c.end))
    fixed: list[Cue] = []
    for cue in ordered:
        start = cue.start
        end = max(cue.end, start + min_duration)
        if fixed and start < fixed[-1].end:
            start = fixed[-1].end
            end = max(end, start + min_duration)
        if end <= start:
            end = start + min_duration
        fixed.append(Cue(start=start, end=end, text=cue.text))
    # Second pass: if a later cue was pushed, keep previous end from overlapping.
    for index in range(len(fixed) - 1):
        if fixed[index].end > fixed[index + 1].start:
            mid = (fixed[index].end + fixed[index + 1].start) / 2
            fixed[index].end = max(fixed[index].start + 0.05, mid)
            fixed[index + 1].start = fixed[index].end
            if fixed[index + 1].end < fixed[index + 1].start + min_duration:
                fixed[index + 1].end = fixed[index + 1].start + min_duration
    return fixed


def parse_timestamp(value: str) -> float:
    value = value.strip().replace(",", ".")
    parts = value.split(":")
    if len(parts) == 3:
        hours, minutes, seconds = parts
        return int(hours) * 3600 + int(minutes) * 60 + float(seconds)
    if len(parts) == 2:
        minutes, seconds = parts
        return int(minutes) * 60 + float(seconds)
    return float(value)


def load_srt(path: Path) -> list[Cue]:
    raw = path.read_text(encoding="utf-8-sig")
    blocks = re.split(r"\n\s*\n", raw.strip())
    cues: list[Cue] = []
    for block in blocks:
        lines = [line.strip("\ufeff") for line in block.splitlines() if line.strip()]
        if len(lines) < 2:
            continue
        timing_line = lines[1] if "-->" in lines[1] else lines[0]
        if "-->" not in timing_line:
            continue
        start_s, end_s = [part.strip() for part in timing_line.split("-->")]
        text_lines = lines[2:] if timing_line is lines[1] else lines[1:]
        text = " ".join(text_lines).strip()
        if text:
            cues.append(Cue(parse_timestamp(start_s), parse_timestamp(end_s.split()[0]), text))
    return cues


def load_json_cues(path: Path) -> list[Cue]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        if "cues" in data:
            rows = data["cues"]
        elif "segments" in data:
            rows = data["segments"]
        else:
            die("JSON cues must be a list or contain 'cues'/'segments'")
            rows = []
    elif isinstance(data, list):
        rows = data
    else:
        die("unsupported JSON cue format")
        rows = []
    cues: list[Cue] = []
    for row in rows:
        text = str(row.get("text") or row.get("narration") or "").strip()
        if not text:
            continue
        start = float(row.get("start", row.get("start_sec", 0.0)))
        end = float(row.get("end", row.get("end_sec", start + DEFAULT_MIN_DURATION)))
        cues.append(Cue(start, end, text))
    return cues


def load_cues(path: Path) -> list[Cue]:
    suffix = path.suffix.lower()
    if suffix == ".srt":
        return load_srt(path)
    if suffix in {".json", ".js"}:
        return load_json_cues(path)
    if suffix in {".ass", ".ssa"}:
        subs = pysubs2.load(str(path))
        return [
            Cue(event.start / 1000.0, event.end / 1000.0, event.plaintext)
            for event in subs.events
            if event.plaintext.strip()
        ]
    die(f"unsupported cue file type: {path}")
    return []


def extract_wav(src: Path, dst: Path, sample_rate: int = 16000) -> None:
    run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(src),
            "-ac",
            "1",
            "-ar",
            str(sample_rate),
            "-c:a",
            "pcm_s16le",
            str(dst),
        ]
    )


def wav_duration_and_params(path: Path) -> tuple[float, wave._wave_params]:
    with wave.open(str(path), "rb") as handle:
        params = handle.getparams()
        frames = handle.getnframes()
        rate = handle.getframerate()
        duration = frames / float(rate)
    return duration, params


def write_wav_chunk(src: Path, dst: Path, start_sec: float, duration_sec: float) -> None:
    with wave.open(str(src), "rb") as reader:
        rate = reader.getframerate()
        channels = reader.getnchannels()
        sampwidth = reader.getsampwidth()
        start_frame = int(start_sec * rate)
        n_frames = int(duration_sec * rate)
        reader.setpos(min(start_frame, reader.getnframes()))
        frames = reader.readframes(n_frames)
    with wave.open(str(dst), "wb") as writer:
        writer.setnchannels(channels)
        writer.setsampwidth(sampwidth)
        writer.setframerate(rate)
        writer.writeframes(frames)


def transcribe_whisper_chunks(
    media: Path,
    *,
    language: str | None,
    model_name: str,
    chunk_sec: float,
) -> list[Cue]:
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        die("faster-whisper is not installed; use --from-cues or pip install faster-whisper")

    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    cues: list[Cue] = []
    with tempfile.TemporaryDirectory(prefix="whisper_chunks_") as tmp:
        wav_path = Path(tmp) / "full.wav"
        extract_wav(media, wav_path)
        duration, _ = wav_duration_and_params(wav_path)
        n_chunks = max(1, math.ceil(duration / chunk_sec))
        for index in range(n_chunks):
            start = index * chunk_sec
            length = min(chunk_sec, max(0.0, duration - start))
            if length <= 0.05:
                continue
            chunk_path = Path(tmp) / f"chunk_{index:04d}.wav"
            write_wav_chunk(wav_path, chunk_path, start, length)
            segments, _info = model.transcribe(
                str(chunk_path),
                language=whisper_language(language),
                word_timestamps=True,
                vad_filter=False,
                condition_on_previous_text=False,
            )
            for segment in segments:
                words = list(segment.words or [])
                if words:
                    bucket: list[str] = []
                    bucket_start = start + float(words[0].start)
                    bucket_end = start + float(words[0].end)
                    for word in words:
                        token = (word.word or "").strip()
                        if not token:
                            continue
                        word_start = start + float(word.start)
                        word_end = start + float(word.end)
                        trial = (" ".join(bucket + [token])).strip()
                        limit_hit = visual_units(trial) > (
                            DEFAULT_MAX_CJK if contains_cjk(trial) else DEFAULT_MAX_LATIN
                        )
                        if bucket and limit_hit:
                            cues.append(Cue(bucket_start, bucket_end, " ".join(bucket).strip()))
                            bucket = [token]
                            bucket_start = word_start
                            bucket_end = word_end
                        else:
                            if not bucket:
                                bucket_start = word_start
                            bucket.append(token)
                            bucket_end = word_end
                    if bucket:
                        cues.append(Cue(bucket_start, bucket_end, " ".join(bucket).strip()))
                else:
                    text = (segment.text or "").strip()
                    if text:
                        cues.append(
                            Cue(start + float(segment.start), start + float(segment.end), text)
                        )
    return cues


def normalize_language_tag(language: str | None) -> str | None:
    if not language or language == "auto":
        return None
    return language.strip()


def whisper_language(language: str | None) -> str | None:
    tag = normalize_language_tag(language)
    if tag is None:
        return None
    lowered = tag.lower().replace("_", "-")
    if lowered in {"zh", "zh-hant", "zh-tw", "zh-hk", "zh-hans", "zh-cn"} or lowered.startswith("zh-"):
        return "zh"
    if lowered.startswith("en"):
        return "en"
    return lowered.split("-")[0]


def is_cjk_language(language: str | None) -> bool:
    if not language:
        return False
    tag = language.strip().lower().replace("_", "-")
    return tag in {"zh", "zh-hant", "zh-tw", "zh-hk", "zh-hans", "zh-cn", "ja", "ko"} or tag.startswith("zh-")


def pick_font(language: str | None) -> str:
    cjk_candidates = [
        Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"),
        Path("/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc"),
        Path("/usr/share/fonts/truetype/wqy/wqy-microhei.ttc"),
    ]
    latin_candidates = [
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
        Path("/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"),
    ]
    if is_cjk_language(language):
        for path in cjk_candidates:
            if path.is_file():
                return "Noto Sans CJK TC" if "CJK" in path.name else "WenQuanYi Micro Hei"
    for path in latin_candidates:
        if path.is_file():
            return "DejaVu Sans" if "DejaVu" in path.name else "Noto Sans"
    return "Arial"


def write_ass(
    cues: list[Cue],
    dest: Path,
    *,
    play_res_x: int,
    play_res_y: int,
    language: str | None,
) -> None:
    subs = pysubs2.SSAFile()
    subs.info["ScriptType"] = "v4.00+"
    subs.info["PlayResX"] = str(play_res_x)
    subs.info["PlayResY"] = str(play_res_y)
    subs.info["WrapStyle"] = WRAP_STYLE_SMART
    subs.info["ScaledBorderAndShadow"] = "yes"
    if subs.info.get("WrapStyle") == FORBIDDEN_WRAP_STYLE:
        die("internal error: WrapStyle 2 disables wrapping")

    fontsize = 64 if play_res_y >= 1000 else 42
    margin_v = 72 if play_res_y >= play_res_x else 160
    style = pysubs2.SSAStyle()
    style.fontname = pick_font(language)
    style.fontsize = fontsize
    style.primarycolor = pysubs2.Color(255, 255, 255, 0)
    style.secondarycolor = pysubs2.Color(255, 0, 0, 0)
    style.outlinecolor = pysubs2.Color(0, 0, 0, 0)
    style.backcolor = pysubs2.Color(0, 0, 0, 128)
    style.bold = False
    style.outline = 3.0
    style.shadow = 0.0
    style.alignment = 2  # bottom-center
    style.marginl = 80
    style.marginr = 80
    style.marginv = margin_v
    style.encoding = 1
    subs.styles["Default"] = style

    for cue in cues:
        event = pysubs2.SSAEvent()
        event.start = int(round(cue.start * 1000))
        event.end = int(round(cue.end * 1000))
        event.style = "Default"
        event.text = cue.text.replace("\n", " ")
        if "\\N" in event.text:
            die("refusing to write a multi-line ASS event")
        subs.events.append(event)

    dest.parent.mkdir(parents=True, exist_ok=True)
    subs.save(str(dest))
    written = dest.read_text(encoding="utf-8")
    if "WrapStyle: 2" in written or "WrapStyle:2" in written:
        die("ASS writer produced WrapStyle 2, which disables wrapping")
    if "WrapStyle: 0" not in written and "WrapStyle:0" not in written:
        # pysubs2 may omit default; force the header line.
        dest.write_text(
            written.replace("[Script Info]\n", "[Script Info]\nWrapStyle: 0\n", 1),
            encoding="utf-8",
        )


def format_srt_timestamp(seconds: float) -> str:
    millis_total = int(round(max(0.0, seconds) * 1000.0))
    hours, rem = divmod(millis_total, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, millis = divmod(rem, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def write_srt(cues: list[Cue], dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    blocks: list[str] = []
    for index, cue in enumerate(cues, start=1):
        text = cue.text.replace("\n", " ").replace("\\N", " ").strip()
        if not text:
            die(f"refusing to write an empty SRT cue at index {index}")
        blocks.append(
            f"{index}\n"
            f"{format_srt_timestamp(cue.start)} --> {format_srt_timestamp(cue.end)}\n"
            f"{text}\n"
        )
    dest.write_text("\n".join(blocks), encoding="utf-8")


def escape_ass_filter_path(path: Path) -> str:
    text = path.resolve().as_posix()
    return text.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def burn_ass(video: Path, ass_path: Path, out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    filt = f"ass={escape_ass_filter_path(ass_path)}"
    run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(video),
            "-vf",
            filt,
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "copy",
            "-movflags",
            "+faststart",
            str(out),
        ]
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Build single-line ASS subtitles (WrapStyle 0, never WrapStyle 2), "
            "optionally export the aligned primary-language .srt, and optionally "
            "hard-burn them with the FFmpeg ass= filter."
        )
    )
    parser.add_argument("--video", help="Input video for burn-in and PlayRes detection")
    parser.add_argument("--audio", help="Narration/audio path for Whisper alignment")
    parser.add_argument("--from-cues", help="Existing JSON/SRT/ASS cue file (skips Whisper)")
    parser.add_argument("--ass", help="Output ASS path")
    parser.add_argument(
        "--srt",
        help="Output primary-language .srt path (aligned cues; YouTube CC source)",
    )
    parser.add_argument("--out", help="Burned-in output video path")
    parser.add_argument("--language", default="auto", help="zh, zh-Hant, en, or auto")
    parser.add_argument("--model", default="small", help="faster-whisper model name")
    parser.add_argument("--chunk-sec", type=float, default=20.0, help="WAV chunk size (default: 20)")
    parser.add_argument("--max-cjk", type=int, default=DEFAULT_MAX_CJK)
    parser.add_argument("--max-latin", type=int, default=DEFAULT_MAX_LATIN)
    parser.add_argument("--min-duration", type=float, default=DEFAULT_MIN_DURATION)
    parser.add_argument("--play-res-x", type=int, default=None)
    parser.add_argument("--play-res-y", type=int, default=None)
    parser.add_argument(
        "--burn-only",
        action="store_true",
        help="Burn an existing --ass file into --video without regenerating cues",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    require_bin("ffmpeg")
    require_bin("ffprobe")
    args = build_parser().parse_args(argv)

    play_x = args.play_res_x
    play_y = args.play_res_y
    if args.video:
        video = Path(args.video)
        if not video.is_file():
            die(f"video not found: {video}")
        width, height, _duration = probe_video_size(video)
        play_x = play_x or width
        play_y = play_y or height
    play_x = play_x or 1920
    play_y = play_y or 1080

    if args.burn_only:
        if not args.video or not args.ass or not args.out:
            die("--burn-only requires --video, --ass, and --out")
        burn_ass(Path(args.video), Path(args.ass), Path(args.out))
        print(json.dumps({"burned": args.out, "ass": args.ass}))
        return 0

    if args.from_cues:
        cues = load_cues(Path(args.from_cues))
    else:
        media = Path(args.audio or args.video or "")
        if not media.is_file():
            die("provide --from-cues or --audio/--video for Whisper alignment")
        cues = transcribe_whisper_chunks(
            media,
            language=args.language,
            model_name=args.model,
            chunk_sec=args.chunk_sec,
        )

    cues = expand_cues(
        cues,
        max_cjk=args.max_cjk,
        max_latin=args.max_latin,
        min_duration=args.min_duration,
    )
    if not cues:
        die("no subtitle cues produced")

    ass_path = Path(args.ass) if args.ass else Path(tempfile.mkstemp(suffix=".ass")[1])
    write_ass(
        cues,
        ass_path,
        play_res_x=play_x,
        play_res_y=play_y,
        language=None if args.language == "auto" else args.language,
    )

    result = {
        "ass": str(ass_path),
        "cue_count": len(cues),
        "wrap_style": WRAP_STYLE_SMART,
        "play_res": [play_x, play_y],
        "language": args.language,
    }
    if args.srt:
        srt_path = Path(args.srt)
        write_srt(cues, srt_path)
        result["srt"] = str(srt_path)
    if args.out:
        if not args.video:
            die("--out requires --video for burn-in")
        burn_ass(Path(args.video), ass_path, Path(args.out))
        result["burned"] = args.out
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
