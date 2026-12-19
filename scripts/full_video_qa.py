#!/usr/bin/env python3
"""Full-length 0:00-to-end technical and visual QA gate.

Original MIT-compatible implementation for the YT- v2.0 skill suite.

Checks:
  1. ffprobe stream/duration/audio/resolution + ebur128/loudnorm loudness
  2. RapidOCR bottom-band scan for multi-line / stacked subtitle bursts
  3. Whisper chunked speech vs burned-in OCR subtitle desync
  4. Missing subtitle gaps during ongoing speech and <0.6s flash subtitles
  5. Non-adjacent repeated clip detection (grayscale+color correlation + dHash)

Exit code 0 on pass, 1 on critical QA failures.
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
from dataclasses import asdict, dataclass, field
from pathlib import Path

import numpy as np
from PIL import Image


LUFS_MIN = -18.5
LUFS_MAX = -13.5
FLASH_SUB_SEC = 0.60
MIN_GAP_SEC = 0.80
DESYNC_FAIL_SEC = 0.85


@dataclass
class Finding:
    code: str
    severity: str
    message: str
    time_sec: float | None = None
    extra: dict = field(default_factory=dict)


def die(message: str, code: int = 1) -> None:
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(code)


def require_bin(name: str) -> None:
    if not shutil.which(name):
        die(f"{name} not found on PATH")


def run(cmd: list[str], *, check: bool = True) -> subprocess.CompletedProcess[str]:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if check and proc.returncode != 0:
        detail = (proc.stderr or proc.stdout or "").strip()
        die(f"command failed ({proc.returncode}): {' '.join(cmd)}\n{detail}")
    return proc


def ffprobe_info(path: Path) -> dict:
    proc = run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_streams",
            "-show_format",
            "-of",
            "json",
            str(path),
        ]
    )
    return json.loads(proc.stdout)


def measure_loudness(path: Path) -> dict[str, float | None]:
    ebur = run(
        ["ffmpeg", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
        check=False,
    )
    integrated = None
    true_peak = None
    match_i = re.findall(r"I:\s+(-?[\d.]+)\s+LUFS", ebur.stderr)
    match_tp = re.findall(r"Peak:\s+(-?[\d.]+)\s+dBFS", ebur.stderr)
    if match_i:
        integrated = float(match_i[-1])
    if match_tp:
        true_peak = float(match_tp[-1])

    loud = run(
        [
            "ffmpeg",
            "-i",
            str(path),
            "-af",
            "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
            "-f",
            "null",
            "-",
        ],
        check=False,
    )
    input_i = None
    json_match = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", loud.stderr, re.DOTALL)
    if json_match:
        payload = json.loads(json_match.group(0))
        try:
            input_i = float(payload.get("input_i"))
        except (TypeError, ValueError):
            input_i = None
    return {"ebur128_i": integrated, "ebur128_tp": true_peak, "loudnorm_input_i": input_i}


def extract_wav(src: Path, dst: Path) -> None:
    run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(src),
            "-ac",
            "1",
            "-ar",
            "16000",
            "-c:a",
            "pcm_s16le",
            str(dst),
        ]
    )


def wav_duration(path: Path) -> float:
    with wave.open(str(path), "rb") as handle:
        return handle.getnframes() / float(handle.getframerate())


def write_wav_chunk(src: Path, dst: Path, start_sec: float, duration_sec: float) -> None:
    with wave.open(str(src), "rb") as reader:
        rate = reader.getframerate()
        start_frame = int(start_sec * rate)
        n_frames = int(duration_sec * rate)
        reader.setpos(min(start_frame, reader.getnframes()))
        frames = reader.readframes(n_frames)
        params = reader.getparams()
    with wave.open(str(dst), "wb") as writer:
        writer.setparams(params)
        writer.writeframes(frames)


def sample_frame(video: Path, timestamp: float, dest: Path, duration: float | None = None) -> bool:
    ts = max(0.0, timestamp)
    if duration is not None:
        ts = min(ts, max(0.0, duration - 0.08))
    dest.parent.mkdir(parents=True, exist_ok=True)
    proc = run(
        [
            "ffmpeg",
            "-y",
            "-ss",
            f"{ts:.3f}",
            "-i",
            str(video),
            "-frames:v",
            "1",
            str(dest),
        ],
        check=False,
    )
    if proc.returncode == 0 and dest.is_file() and dest.stat().st_size > 0:
        return True
    # Some encodes cannot seek to the reported container duration. Fall back
    # to the last decodable frame.
    proc = run(
        [
            "ffmpeg",
            "-y",
            "-sseof",
            "-0.15",
            "-i",
            str(video),
            "-frames:v",
            "1",
            str(dest),
        ],
        check=False,
    )
    return proc.returncode == 0 and dest.is_file() and dest.stat().st_size > 0


def crop_letterbox_and_subs(image: Image.Image, subtitle_band: float = 0.18) -> Image.Image:
    arr = np.asarray(image.convert("RGB"))
    gray = arr.mean(axis=2)
    row_mean = gray.mean(axis=1)
    col_mean = gray.mean(axis=0)
    row_idx = np.where(row_mean > 12)[0]
    col_idx = np.where(col_mean > 12)[0]
    top = int(row_idx[0]) if len(row_idx) else 0
    bottom = int(row_idx[-1]) + 1 if len(row_idx) else arr.shape[0]
    left = int(col_idx[0]) if len(col_idx) else 0
    right = int(col_idx[-1]) + 1 if len(col_idx) else arr.shape[1]
    cropped = image.crop((left, top, right, bottom))
    width, height = cropped.size
    keep_h = max(8, int(height * (1.0 - subtitle_band)))
    return cropped.crop((0, 0, width, keep_h))


def dhash(image: Image.Image, hash_size: int = 16) -> np.ndarray:
    gray = image.convert("L").resize((hash_size + 1, hash_size), Image.Resampling.LANCZOS)
    pixels = np.asarray(gray, dtype=np.int16)
    return pixels[:, 1:] > pixels[:, :-1]


def hamming(a: np.ndarray, b: np.ndarray) -> int:
    return int(np.count_nonzero(a != b))


def color_signature(image: Image.Image) -> np.ndarray:
    small = np.asarray(image.convert("RGB").resize((48, 27), Image.Resampling.LANCZOS), dtype=np.float32)
    return small.reshape(-1)


def correlation(a: np.ndarray, b: np.ndarray) -> float:
    if a.std() < 1e-3 or b.std() < 1e-3:
        return 1.0 if np.allclose(a, b, atol=2.0) else 0.0
    value = np.corrcoef(a, b)[0, 1]
    if np.isnan(value):
        return 0.0
    return float(value)


def detect_repeated_clips(
    video: Path,
    duration: float,
    out_dir: Path,
    *,
    interval: float,
) -> tuple[list[Finding], list[dict]]:
    findings: list[Finding] = []
    samples: list[dict] = []
    timestamps = []
    last_safe = max(0.0, duration - 0.08)
    t = 0.0
    while t <= last_safe + 1e-6:
        timestamps.append(min(t, last_safe))
        t += interval
    if not timestamps:
        timestamps.append(0.0)
    elif timestamps[-1] < last_safe - 0.05:
        timestamps.append(last_safe)

    with tempfile.TemporaryDirectory(prefix="qa_frames_") as tmp:
        for index, ts in enumerate(timestamps):
            frame_path = Path(tmp) / f"f{index:04d}.jpg"
            if not sample_frame(video, ts, frame_path, duration=duration):
                continue
            image = Image.open(frame_path).convert("RGB")
            content = crop_letterbox_and_subs(image)
            samples.append(
                {
                    "time": ts,
                    "hash": dhash(content),
                    "color": color_signature(content),
                    "gray": np.asarray(
                        content.convert("L").resize((64, 36), Image.Resampling.LANCZOS),
                        dtype=np.float32,
                    ).reshape(-1),
                    "path": frame_path,
                    "image": image.copy(),
                }
            )

        def similar(a: dict, b: dict) -> tuple[bool, int, float, float]:
            dist = hamming(a["hash"], b["hash"])
            corr = correlation(a["gray"], b["gray"])
            color_corr = correlation(a["color"], b["color"])
            ok = dist <= 4 and corr >= 0.992 and color_corr >= 0.992
            return ok, dist, corr, color_corr

        proof_count = 0
        min_gap = max(2.0, interval * 3)
        flagged_until = -1.0
        for i in range(len(samples)):
            if samples[i]["time"] <= flagged_until:
                continue
            for j in range(i + 1, len(samples)):
                dt = samples[j]["time"] - samples[i]["time"]
                if dt < min_gap:
                    continue
                ok, dist, corr, color_corr = similar(samples[i], samples[j])
                if not ok:
                    continue
                # A repeated clip lasts longer than a single coincidental frame.
                streak = 1
                k = 1
                while i + k < len(samples) and j + k < len(samples):
                    nxt_ok, _, _, _ = similar(samples[i + k], samples[j + k])
                    if not nxt_ok:
                        break
                    streak += 1
                    k += 1
                streak_dur = samples[min(i + streak - 1, len(samples) - 1)]["time"] - samples[i]["time"]
                if streak < 2 and streak_dur < 0.8:
                    continue
                findings.append(
                    Finding(
                        code="repeated_clip",
                        severity="critical",
                        message=(
                            f"non-adjacent repeated visual at {samples[i]['time']:.2f}s "
                            f"and {samples[j]['time']:.2f}s "
                            f"(dHash={dist}, gray_corr={corr:.3f}, color_corr={color_corr:.3f}, "
                            f"streak={streak})"
                        ),
                        time_sec=samples[j]["time"],
                        extra={
                            "first_sec": samples[i]["time"],
                            "second_sec": samples[j]["time"],
                            "dhash": dist,
                            "gray_corr": corr,
                            "color_corr": color_corr,
                            "streak": streak,
                        },
                    )
                )
                flagged_until = samples[j]["time"]
                if proof_count < 6:
                    proof = out_dir / f"proof_repeat_{proof_count:02d}.jpg"
                    canvas = Image.new(
                        "RGB",
                        (samples[i]["image"].width * 2, samples[i]["image"].height),
                    )
                    canvas.paste(samples[i]["image"], (0, 0))
                    canvas.paste(samples[j]["image"], (samples[i]["image"].width, 0))
                    canvas.save(proof, quality=85)
                    proof_count += 1
                break
            if proof_count >= 6:
                break
    serializable = [{"time": s["time"]} for s in samples]
    return findings, serializable


def load_rapidocr():
    try:
        from rapidocr_onnxruntime import RapidOCR

        return RapidOCR()
    except ImportError:
        try:
            from rapidocr import RapidOCR

            return RapidOCR()
        except ImportError:
            die("RapidOCR is not installed; pass --no-ocr or pip install rapidocr-onnxruntime")


def ocr_bottom_band(engine, image: Image.Image) -> list[str]:
    width, height = image.size
    top = int(height * 0.72)
    band = image.crop((0, top, width, height))
    arr = np.asarray(band.convert("RGB"))
    result, _ = engine(arr)
    lines: list[str] = []
    if not result:
        return lines
    # RapidOCR returns boxes with text; cluster by vertical center to count lines.
    rows: list[tuple[float, str]] = []
    for item in result:
        box, text, score = item[0], item[1], item[2]
        if not text or float(score) < 0.45:
            continue
        ys = [pt[1] for pt in box]
        rows.append((sum(ys) / len(ys), str(text).strip()))
    rows.sort(key=lambda row: row[0])
    clustered: list[list[str]] = []
    last_y = None
    for y, text in rows:
        if last_y is None or abs(y - last_y) > max(12, height * 0.025):
            clustered.append([text])
        else:
            clustered[-1].append(text)
        last_y = y
    for group in clustered:
        joined = " ".join(group).strip()
        if joined:
            lines.append(joined)
    return lines


def scan_subtitles_ocr(
    video: Path,
    duration: float,
    out_dir: Path,
    *,
    interval: float,
) -> tuple[list[Finding], list[dict]]:
    engine = load_rapidocr()
    findings: list[Finding] = []
    timeline: list[dict] = []
    proof_saved = 0
    t = 0.0
    with tempfile.TemporaryDirectory(prefix="qa_ocr_") as tmp:
        while t < duration - 0.04:
            frame_path = Path(tmp) / "frame.jpg"
            if not sample_frame(video, t, frame_path, duration=duration):
                t += interval
                continue
            image = Image.open(frame_path).convert("RGB")
            lines = ocr_bottom_band(engine, image)
            timeline.append({"time": t, "lines": lines, "line_count": len(lines)})
            if len(lines) >= 2:
                findings.append(
                    Finding(
                        code="stacked_subtitles",
                        severity="critical",
                        message=f"{len(lines)} simultaneous subtitle lines at {t:.2f}s",
                        time_sec=t,
                        extra={"lines": lines},
                    )
                )
                if proof_saved < 4:
                    image.save(out_dir / f"proof_stacked_{proof_saved:02d}.jpg", quality=85)
                    proof_saved += 1
            t += interval
    return findings, timeline


def whisper_speech_segments(media: Path, language: str, chunk_sec: float = 20.0) -> list[dict]:
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        die("faster-whisper is not installed; pass --no-whisper or pip install faster-whisper")
    model = WhisperModel("small", device="cpu", compute_type="int8")
    segments_out: list[dict] = []
    with tempfile.TemporaryDirectory(prefix="qa_whisper_") as tmp:
        wav_path = Path(tmp) / "full.wav"
        extract_wav(media, wav_path)
        duration = wav_duration(wav_path)
        n_chunks = max(1, math.ceil(duration / chunk_sec))
        lang = None if language == "auto" else language
        for index in range(n_chunks):
            start = index * chunk_sec
            length = min(chunk_sec, max(0.0, duration - start))
            if length <= 0.05:
                continue
            chunk_path = Path(tmp) / f"c{index:04d}.wav"
            write_wav_chunk(wav_path, chunk_path, start, length)
            segments, _info = model.transcribe(
                str(chunk_path),
                language=lang,
                word_timestamps=False,
                vad_filter=False,
            )
            for segment in segments:
                text = (segment.text or "").strip()
                if not text:
                    continue
                segments_out.append(
                    {
                        "start": start + float(segment.start),
                        "end": start + float(segment.end),
                        "text": text,
                    }
                )
    return segments_out


def subtitle_events_from_ocr(timeline: list[dict], interval: float) -> list[dict]:
    events: list[dict] = []
    current = None
    for sample in timeline:
        text = " | ".join(sample["lines"]).strip()
        t = sample["time"]
        if text:
            if current and current["text"] == text:
                current["end"] = t + interval
            else:
                if current:
                    events.append(current)
                current = {"start": t, "end": t + interval, "text": text}
        elif current:
            events.append(current)
            current = None
    if current:
        events.append(current)
    return events


def check_flash_and_gaps(
    speech: list[dict],
    sub_events: list[dict],
    ocr_timeline: list[dict],
) -> list[Finding]:
    findings: list[Finding] = []
    for event in sub_events:
        dur = event["end"] - event["start"]
        if 0 < dur < FLASH_SUB_SEC:
            findings.append(
                Finding(
                    code="flash_subtitle",
                    severity="critical",
                    message=f"subtitle flash {dur:.2f}s at {event['start']:.2f}s: {event['text'][:80]}",
                    time_sec=event["start"],
                )
            )

    def subtitle_at(ts: float) -> str:
        for sample in ocr_timeline:
            if abs(sample["time"] - ts) <= 0.35:
                return " ".join(sample["lines"]).strip()
        for event in sub_events:
            if event["start"] <= ts <= event["end"]:
                return event["text"]
        return ""

    for seg in speech:
        mid = (seg["start"] + seg["end"]) / 2
        if not subtitle_at(mid) and (seg["end"] - seg["start"]) >= MIN_GAP_SEC:
            findings.append(
                Finding(
                    code="missing_subtitle_gap",
                    severity="critical",
                    message=f"speech without burned-in subtitle around {mid:.2f}s: {seg['text'][:80]}",
                    time_sec=mid,
                )
            )
        # Desync: nearest subtitle event should overlap the speech window.
        overlaps = [
            event
            for event in sub_events
            if event["end"] >= seg["start"] - DESYNC_FAIL_SEC
            and event["start"] <= seg["end"] + DESYNC_FAIL_SEC
        ]
        if not overlaps and (seg["end"] - seg["start"]) >= 0.4:
            findings.append(
                Finding(
                    code="subtitle_desync",
                    severity="critical",
                    message=f"no overlapping subtitle for speech {seg['start']:.2f}-{seg['end']:.2f}s",
                    time_sec=seg["start"],
                )
            )
        elif overlaps:
            nearest = min(overlaps, key=lambda event: abs(event["start"] - seg["start"]))
            offset = abs(nearest["start"] - seg["start"])
            if offset > DESYNC_FAIL_SEC and nearest["start"] > seg["end"]:
                findings.append(
                    Finding(
                        code="subtitle_desync",
                        severity="critical",
                        message=(
                            f"subtitle offset {offset:.2f}s vs speech at {seg['start']:.2f}s"
                        ),
                        time_sec=seg["start"],
                    )
                )
    return findings


def write_reports(out_dir: Path, report: dict) -> None:
    (out_dir / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    lines = [
        f"# Full video QA report",
        "",
        f"- Video: `{report['video']}`",
        f"- Result: **{report['result']}**",
        f"- Duration: {report.get('duration_sec')}",
        f"- Resolution: {report.get('resolution')}",
        f"- Loudness I: {report.get('loudness', {}).get('ebur128_i')}",
        "",
        "## Findings",
        "",
    ]
    if not report["findings"]:
        lines.append("No findings.")
    else:
        for item in report["findings"]:
            stamp = "" if item.get("time_sec") is None else f" @ {item['time_sec']:.2f}s"
            lines.append(f"- `{item['severity']}` `{item['code']}`{stamp}: {item['message']}")
    (out_dir / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run a full-length 0:00-to-end QA gate and write report.json / report.md / proof frames."
    )
    parser.add_argument("--video", required=True, help="Final video path")
    parser.add_argument("--out", required=True, help="Output directory for reports and proof frames")
    parser.add_argument("--language", choices=["zh", "en", "auto"], default="auto")
    parser.add_argument(
        "--skip-subtitles",
        action="store_true",
        help="Skip burned-in subtitle checks (Tier A sleep/ambient default)",
    )
    parser.add_argument("--no-whisper", action="store_true", help="Skip Whisper speech alignment")
    parser.add_argument("--no-ocr", action="store_true", help="Skip RapidOCR subtitle scan")
    parser.add_argument("--sample-interval", type=float, default=0.5, help="Frame sample interval seconds")
    parser.add_argument(
        "--expect-aspect",
        choices=["16:9", "9:16", "any"],
        default="any",
        help="Optional aspect-ratio check",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    require_bin("ffmpeg")
    require_bin("ffprobe")
    args = build_parser().parse_args(argv)
    video = Path(args.video)
    if not video.is_file():
        die(f"video not found: {video}")
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    findings: list[Finding] = []
    info = ffprobe_info(video)
    streams = info.get("streams") or []
    video_streams = [s for s in streams if s.get("codec_type") == "video"]
    audio_streams = [s for s in streams if s.get("codec_type") == "audio"]
    duration = float(info.get("format", {}).get("duration") or 0.0)
    width = int(video_streams[0]["width"]) if video_streams else 0
    height = int(video_streams[0]["height"]) if video_streams else 0

    if not video_streams:
        findings.append(Finding("missing_video", "critical", "no video stream"))
    if not audio_streams:
        findings.append(Finding("missing_audio", "critical", "no audio stream"))
    if duration <= 0.2:
        findings.append(Finding("bad_duration", "critical", f"duration too short: {duration}"))
    if width < 16 or height < 16:
        findings.append(Finding("bad_resolution", "critical", f"invalid resolution {width}x{height}"))
    if args.expect_aspect == "16:9" and height and abs((width / height) - (16 / 9)) > 0.08:
        findings.append(Finding("aspect", "critical", f"expected 16:9, got {width}x{height}"))
    if args.expect_aspect == "9:16" and width and abs((width / height) - (9 / 16)) > 0.08:
        findings.append(Finding("aspect", "critical", f"expected 9:16, got {width}x{height}"))

    loudness = measure_loudness(video) if audio_streams else {}
    integrated = loudness.get("ebur128_i")
    if integrated is None:
        integrated = loudness.get("loudnorm_input_i")
    if audio_streams:
        if integrated is None:
            findings.append(Finding("loudness_unreadable", "critical", "could not measure integrated loudness"))
        elif not (LUFS_MIN <= float(integrated) <= LUFS_MAX):
            findings.append(
                Finding(
                    "loudness",
                    "critical",
                    f"integrated loudness {integrated} LUFS outside -14 to -18 target window",
                )
            )

    # Proof frames at start / mid / end.
    if duration > 0 and video_streams:
        for label, ts in (("start", min(0.4, duration / 4)), ("mid", duration / 2), ("end", max(0.0, duration - 0.25))):
            sample_frame(video, ts, out_dir / f"proof_{label}.jpg", duration=duration)

    ocr_timeline: list[dict] = []
    speech: list[dict] = []
    if not args.skip_subtitles and not args.no_ocr:
        ocr_findings, ocr_timeline = scan_subtitles_ocr(
            video, duration, out_dir, interval=max(0.25, args.sample_interval)
        )
        findings.extend(ocr_findings)

    if not args.skip_subtitles and not args.no_whisper:
        speech = whisper_speech_segments(video, args.language)

    if not args.skip_subtitles and ocr_timeline and speech:
        events = subtitle_events_from_ocr(ocr_timeline, max(0.25, args.sample_interval))
        findings.extend(check_flash_and_gaps(speech, events, ocr_timeline))
    elif not args.skip_subtitles and not args.no_ocr and not args.no_whisper and speech and not ocr_timeline:
        findings.append(Finding("ocr_missing", "critical", "OCR timeline empty while Whisper found speech"))

    repeat_findings, _samples = detect_repeated_clips(
        video, duration, out_dir, interval=max(0.4, args.sample_interval)
    )
    findings.extend(repeat_findings)

    critical = [item for item in findings if item.severity == "critical"]
    report = {
        "video": str(video),
        "result": "FAIL" if critical else "PASS",
        "duration_sec": duration,
        "resolution": f"{width}x{height}",
        "audio_streams": len(audio_streams),
        "video_streams": len(video_streams),
        "loudness": loudness,
        "language": args.language,
        "skip_subtitles": args.skip_subtitles,
        "no_whisper": args.no_whisper,
        "no_ocr": args.no_ocr,
        "findings": [asdict(item) for item in findings],
        "critical_count": len(critical),
    }
    write_reports(out_dir, report)
    print(json.dumps({"result": report["result"], "critical_count": len(critical), "out": str(out_dir)}, indent=2))
    return 1 if critical else 0


if __name__ == "__main__":
    raise SystemExit(main())
