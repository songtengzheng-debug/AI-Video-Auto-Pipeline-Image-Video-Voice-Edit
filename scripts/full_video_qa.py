#!/usr/bin/env python3
"""Full-length 0:00-to-end technical and visual QA gate.

Original MIT-compatible implementation for the YT- v2.3 skill suite.

Checks:
  1. ffprobe stream/duration/audio/resolution + ebur128/loudnorm loudness
  2. RapidOCR bottom-band scan for multi-line / stacked subtitle bursts
  3. Whisper chunked speech vs burned-in OCR subtitle desync
  4. Missing subtitle gaps during ongoing speech and <0.6s flash subtitles
  5. Non-adjacent repeated clip detection (grayscale+color correlation + dHash)
  6. Background jitter and brightness flicker (phase correlation, native fps)
  7. Optional bilingual SRT gate (--zh-srt/--en-srt or --bilingual-srt)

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

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))
from check_bilingual_srt import TIMESTAMP_TOLERANCE_SEC, check_bilingual_srt  # noqa: E402


LUFS_MIN = -18.5
LUFS_MAX = -13.5
FLASH_SUB_SEC = 0.60
MIN_GAP_SEC = 0.80
DESYNC_FAIL_SEC = 0.85
JITTER_UPPER_FRAC = 0.60
JITTER_CUT_MAD = 8.0
JITTER_JUMP_PX = 0.5
JITTER_JUMPS_PER_SEC = 3.0
JITTER_DETREND_AMP_PX = 0.6
JITTER_LUMA_JUMP = 3.0
JITTER_DEFAULT_SECONDS = 30.0
JITTER_BLUR_SIGMA = 1.5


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
        if language == "auto":
            lang = None
        elif str(language).lower().startswith("zh"):
            lang = "zh"
        else:
            lang = language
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


def _parabolic_offset(left: float, center: float, right: float) -> float:
    denom = left - 2.0 * center + right
    if abs(denom) < 1e-12:
        return 0.0
    return 0.5 * (left - right) / denom


def _hann2d(height: int, width: int) -> np.ndarray:
    return np.outer(np.hanning(height), np.hanning(width)).astype(np.float32)


def phase_correlate_subpixel(prev: np.ndarray, curr: np.ndarray) -> tuple[float, float, float]:
    """Return (dx, dy, peak) from FFT phase correlation with parabolic refinement."""
    window = _hann2d(*prev.shape)
    a = (prev - float(prev.mean())) * window
    b = (curr - float(curr.mean())) * window
    fa = np.fft.rfft2(a)
    fb = np.fft.rfft2(b)
    cross = np.conj(fa) * fb
    mag = np.abs(cross)
    mag[mag < 1e-12] = 1e-12
    corr = np.fft.fftshift(np.fft.irfft2(cross / mag, s=prev.shape))
    peak_y, peak_x = np.unravel_index(int(np.argmax(corr)), corr.shape)
    height, width = corr.shape

    def at(y: int, x: int) -> float:
        return float(corr[y % height, x % width])

    delta_y = _parabolic_offset(at(peak_y - 1, peak_x), at(peak_y, peak_x), at(peak_y + 1, peak_x))
    delta_x = _parabolic_offset(at(peak_y, peak_x - 1), at(peak_y, peak_x), at(peak_y, peak_x + 1))
    shift_y = (peak_y + delta_y) - height / 2.0
    shift_x = (peak_x + delta_x) - width / 2.0
    if shift_x > width / 2.0:
        shift_x -= width
    if shift_y > height / 2.0:
        shift_y -= height
    if shift_x < -width / 2.0:
        shift_x += width
    if shift_y < -height / 2.0:
        shift_y += height
    return float(shift_x), float(shift_y), float(corr[peak_y, peak_x])


def _box_blur(frame: np.ndarray, radius: int = 2) -> np.ndarray:
    """Separable box blur used only for scene-cut MAD, not for shift estimates."""
    if radius <= 0:
        return frame
    width = radius * 2 + 1
    pad = np.pad(frame, ((0, 0), (radius, radius)), mode="edge")
    integ = np.pad(np.cumsum(pad, axis=1, dtype=np.float32), ((0, 0), (1, 0)), mode="constant")
    horiz = (integ[:, width:] - integ[:, :-width]) / width
    pad_v = np.pad(horiz, ((radius, radius), (0, 0)), mode="edge")
    integ_v = np.pad(np.cumsum(pad_v, axis=0, dtype=np.float32), ((1, 0), (0, 0)), mode="constant")
    return (integ_v[width:, :] - integ_v[:-width, :]) / width


def _p2p(values: np.ndarray) -> float:
    if values.size == 0:
        return 0.0
    return float(values.max() - values.min())


def _detrend_amplitude(xs: np.ndarray, ys: np.ndarray) -> dict[str, float]:
    n = int(xs.size)
    if n < 3:
        return {
            "linear_px": 0.0,
            "moving_average_px": 0.0,
            "amplitude_px": 0.0,
        }
    t = np.arange(n, dtype=np.float64)
    lin_x = xs - np.polyval(np.polyfit(t, xs, 1), t)
    lin_y = ys - np.polyval(np.polyfit(t, ys, 1), t)
    linear = math.hypot(_p2p(lin_x), _p2p(lin_y))

    window = min(15, n if n % 2 == 1 else n - 1)
    window = max(3, window)
    kernel = np.ones(window, dtype=np.float64) / window
    pad = window // 2
    ma_x = np.convolve(xs, kernel, mode="same")
    ma_y = np.convolve(ys, kernel, mode="same")
    res_x = (xs - ma_x)[pad : n - pad] if n > 2 * pad else (xs - ma_x)
    res_y = (ys - ma_y)[pad : n - pad] if n > 2 * pad else (ys - ma_y)
    moving = math.hypot(_p2p(res_x), _p2p(res_y))
    # Linear detrend leaves slow zoom curvature; the moving-average residual
    # is the wobble amplitude used for the 0.6 px gate. Both values are reported.
    return {
        "linear_px": float(linear),
        "moving_average_px": float(moving),
        "amplitude_px": float(moving),
    }


def _analysis_windows(duration: float, budget: float) -> list[tuple[float, float]]:
    if duration <= 0:
        return []
    if budget <= 0 or duration <= budget + 1e-6:
        return [(0.0, duration)]
    count = 5
    win = budget / count
    starts = [
        0.0,
        max(0.0, duration * 0.25 - win / 2),
        max(0.0, duration * 0.50 - win / 2),
        max(0.0, duration * 0.75 - win / 2),
        max(0.0, duration - win),
    ]
    windows: list[tuple[float, float]] = []
    for start in starts:
        start = min(start, max(0.0, duration - win))
        end = min(duration, start + win)
        if windows and start <= windows[-1][1] + 1e-3:
            windows[-1] = (windows[-1][0], max(windows[-1][1], end))
        else:
            windows.append((start, end))
    return windows


def _in_windows(ts: float, windows: list[tuple[float, float]]) -> bool:
    return any(start - 1e-6 <= ts <= end + 1e-6 for start, end in windows)


def iter_upper_gray_frames(video: Path, width: int, height: int, crop_h: int):
    cmd = [
        "ffmpeg",
        "-v",
        "error",
        "-i",
        str(video),
        "-vf",
        f"crop={width}:{crop_h}:0:0,format=gray",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "gray",
        "-",
    ]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.stdout is not None
    frame_size = width * crop_h
    try:
        while True:
            buf = proc.stdout.read(frame_size)
            if len(buf) < frame_size:
                break
            yield np.frombuffer(buf, dtype=np.uint8).reshape(crop_h, width).astype(np.float32)
    finally:
        proc.stdout.close()
        proc.wait()


def analyze_background_jitter(
    video: Path,
    *,
    width: int,
    height: int,
    fps: float,
    duration: float,
    max_seconds: float,
) -> tuple[list[Finding], dict]:
    findings: list[Finding] = []
    crop_h = max(8, int(height * JITTER_UPPER_FRAC))
    if crop_h % 2:
        crop_h -= 1
    fps = fps if fps > 1e-3 else 30.0
    windows = _analysis_windows(duration, max_seconds)
    metrics: dict = {
        "enabled": True,
        "upper_fraction": JITTER_UPPER_FRAC,
        "crop": [width, crop_h],
        "fps": fps,
        "analysis_windows": [{"start": s, "end": e} for s, e in windows],
        "frames_decoded": 0,
        "pairs_analyzed": 0,
        "cut_pairs": 0,
        "jump_count": 0,
        "jumps_per_sec": 0.0,
        "max_shift_px": 0.0,
        "max_detrended_amp_px": 0.0,
        "max_luma_jump": 0.0,
        "thresholds": {
            "cut_mad": JITTER_CUT_MAD,
            "jump_px": JITTER_JUMP_PX,
            "jumps_per_sec": JITTER_JUMPS_PER_SEC,
            "detrended_amp_px": JITTER_DETREND_AMP_PX,
            "luma_jump": JITTER_LUMA_JUMP,
        },
        "shots": [],
    }

    prev = None
    prev_blur = None
    prev_luma = None
    frame_index = 0
    shot_dx: list[float] = []
    shot_dy: list[float] = []
    shot_jumps = 0
    shot_pairs = 0
    shot_start = 0.0
    max_shift = 0.0
    max_luma_jump = 0.0
    max_amp = 0.0
    total_jumps = 0
    total_pairs = 0
    cut_pairs = 0
    flicker_reports = 0

    def close_shot(end_time: float) -> None:
        nonlocal shot_dx, shot_dy, shot_jumps, shot_pairs, max_amp, total_jumps, total_pairs
        if shot_pairs <= 0:
            shot_dx, shot_dy = [], []
            shot_jumps = 0
            shot_pairs = 0
            return
        xs = np.cumsum(np.asarray([0.0] + shot_dx, dtype=np.float64))
        ys = np.cumsum(np.asarray([0.0] + shot_dy, dtype=np.float64))
        detrend = _detrend_amplitude(xs, ys)
        shot_dur = shot_pairs / fps
        jumps_per_sec = shot_jumps / shot_dur if shot_dur > 0 else 0.0
        shot_info = {
            "start_sec": shot_start,
            "end_sec": end_time,
            "pairs": shot_pairs,
            "jumps": shot_jumps,
            "jumps_per_sec": jumps_per_sec,
            "detrended_amp_px": detrend["amplitude_px"],
            "linear_amp_px": detrend["linear_px"],
            "moving_average_amp_px": detrend["moving_average_px"],
        }
        metrics["shots"].append(shot_info)
        max_amp = max(max_amp, detrend["amplitude_px"])
        total_jumps += shot_jumps
        total_pairs += shot_pairs
        if jumps_per_sec > JITTER_JUMPS_PER_SEC:
            findings.append(
                Finding(
                    code="background_jitter",
                    severity="critical",
                    message=(
                        f"background shift >= {JITTER_JUMP_PX:.1f}px on {jumps_per_sec:.2f} "
                        f"frames/sec in shot {shot_start:.2f}-{end_time:.2f}s "
                        f"(limit {JITTER_JUMPS_PER_SEC:.1f}/s)"
                    ),
                    time_sec=shot_start,
                    extra=shot_info,
                )
            )
        if detrend["amplitude_px"] > JITTER_DETREND_AMP_PX:
            findings.append(
                Finding(
                    code="background_jitter_amplitude",
                    severity="critical",
                    message=(
                        f"detrended background amplitude {detrend['amplitude_px']:.3f}px "
                        f"exceeds {JITTER_DETREND_AMP_PX:.1f}px in shot "
                        f"{shot_start:.2f}-{end_time:.2f}s"
                    ),
                    time_sec=shot_start,
                    extra=shot_info,
                )
            )
        shot_dx, shot_dy = [], []
        shot_jumps = 0
        shot_pairs = 0

    for frame in iter_upper_gray_frames(video, width, height, crop_h):
        ts = frame_index / fps
        metrics["frames_decoded"] += 1
        luma = float(frame.mean())
        blur = _box_blur(frame, radius=2)
        analyze = _in_windows(ts, windows)
        if prev is not None and analyze:
            mad = float(np.mean(np.abs(blur - prev_blur)))
            if mad > JITTER_CUT_MAD:
                cut_pairs += 1
                close_shot(ts)
                shot_start = ts
            else:
                dx, dy, _peak = phase_correlate_subpixel(prev, frame)
                shift = math.hypot(dx, dy)
                max_shift = max(max_shift, shift)
                if not shot_dx and shot_pairs == 0:
                    shot_start = ts - 1.0 / fps
                shot_dx.append(dx)
                shot_dy.append(dy)
                shot_pairs += 1
                if shift >= JITTER_JUMP_PX:
                    shot_jumps += 1
                luma_jump = abs(luma - float(prev_luma))
                max_luma_jump = max(max_luma_jump, luma_jump)
                if luma_jump > JITTER_LUMA_JUMP and flicker_reports < 8:
                    findings.append(
                        Finding(
                            code="brightness_flicker",
                            severity="critical",
                            message=(
                                f"non-cut luminance jump {luma_jump:.2f} at {ts:.2f}s "
                                f"(limit {JITTER_LUMA_JUMP:.1f})"
                            ),
                            time_sec=ts,
                            extra={"luma_jump": luma_jump, "mad": mad},
                        )
                    )
                    flicker_reports += 1
        elif prev is not None and not analyze:
            close_shot(ts)
            shot_start = ts
        prev = frame
        prev_blur = blur
        prev_luma = luma
        frame_index += 1

    close_shot(duration if duration > 0 else frame_index / fps)
    within_sec = total_pairs / fps if fps else 0.0
    metrics["pairs_analyzed"] = total_pairs
    metrics["cut_pairs"] = cut_pairs
    metrics["jump_count"] = total_jumps
    metrics["jumps_per_sec"] = (total_jumps / within_sec) if within_sec > 0 else 0.0
    metrics["max_shift_px"] = max_shift
    metrics["max_detrended_amp_px"] = max_amp
    metrics["max_luma_jump"] = max_luma_jump
    metrics["blur_sigma_note"] = (
        "Scene-cut MAD uses a light blur of the upper-60% crop so 1px rounding "
        "jitter is not mistaken for a hard cut; threshold remains 8.0."
    )
    return findings, metrics


def write_reports(out_dir: Path, report: dict) -> None:
    (out_dir / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    jitter = report.get("jitter") or {}
    bilingual = report.get("bilingual_srt") or {}
    lines = [
        f"# Full video QA report",
        "",
        f"- Video: `{report['video']}`",
        f"- Result: **{report['result']}**",
        f"- Duration: {report.get('duration_sec')}",
        f"- Resolution: {report.get('resolution')}",
        f"- Loudness I: {report.get('loudness', {}).get('ebur128_i')}",
        "",
        "## Bilingual SRT (zh-Hant + en)",
        "",
    ]
    if not bilingual or bilingual.get("enabled") is False:
        lines.append("Bilingual SRT check skipped (pass --zh-srt and --en-srt to enable).")
    else:
        lines.extend(
            [
                f"- Result: **{bilingual.get('result')}**",
                f"- zh-Hant: `{bilingual.get('zh_srt')}` ({bilingual.get('zh_cue_count')} cues)",
                f"- en: `{bilingual.get('en_srt')}` ({bilingual.get('en_cue_count')} cues)",
                f"- Max start drift: {bilingual.get('max_start_drift_sec')} s",
                f"- Max end drift: {bilingual.get('max_end_drift_sec')} s",
                f"- Tolerance: {bilingual.get('tolerance_sec')} s",
            ]
        )
    lines.extend(["", "## Background jitter and brightness flicker", ""])
    if not jitter or jitter.get("enabled") is False:
        lines.append("Jitter/flicker check skipped.")
    else:
        lines.extend(
            [
                f"- Frames decoded: {jitter.get('frames_decoded')}",
                f"- Within-shot pairs: {jitter.get('pairs_analyzed')}",
                f"- Scene-cut pairs excluded: {jitter.get('cut_pairs')}",
                f"- Jitter jumps (>= 0.5 px): {jitter.get('jump_count')}",
                f"- Jitter jumps/sec: {jitter.get('jumps_per_sec')}",
                f"- Max frame shift: {jitter.get('max_shift_px')} px",
                f"- Max detrended amplitude: {jitter.get('max_detrended_amp_px')} px",
                f"- Max non-cut luminance jump: {jitter.get('max_luma_jump')}",
                f"- Thresholds: jumps/sec <= {JITTER_JUMPS_PER_SEC}, "
                f"detrended amp <= {JITTER_DETREND_AMP_PX} px, "
                f"luma jump <= {JITTER_LUMA_JUMP}",
            ]
        )
    lines.extend(["", "## Findings", ""])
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
    parser.add_argument("--language", choices=["zh", "zh-Hant", "en", "auto"], default="auto")
    parser.add_argument(
        "--skip-subtitles",
        action="store_true",
        help="Skip burned-in subtitle checks (Tier A sleep/ambient default)",
    )
    parser.add_argument("--no-whisper", action="store_true", help="Skip Whisper speech alignment")
    parser.add_argument("--no-ocr", action="store_true", help="Skip RapidOCR subtitle scan")
    parser.add_argument(
        "--skip-jitter",
        action="store_true",
        help="Skip background jitter and brightness flicker analysis",
    )
    parser.add_argument(
        "--jitter-seconds",
        type=float,
        default=JITTER_DEFAULT_SECONDS,
        help="Native-fps jitter analysis budget in seconds (0 = full video; default: 30)",
    )
    parser.add_argument("--sample-interval", type=float, default=0.5, help="Frame sample interval seconds")
    parser.add_argument(
        "--expect-aspect",
        choices=["16:9", "9:16", "any"],
        default="any",
        help="Optional aspect-ratio check",
    )
    parser.add_argument("--zh-srt", help="Traditional Chinese YouTube CC .srt path")
    parser.add_argument("--en-srt", help="English YouTube CC .srt path")
    parser.add_argument(
        "--bilingual-srt",
        nargs=2,
        metavar=("ZH_SRT", "EN_SRT"),
        help="Bilingual SRT pair: zh-Hant path then en path",
    )
    parser.add_argument(
        "--srt-tolerance",
        type=float,
        default=TIMESTAMP_TOLERANCE_SEC,
        help="Max bilingual SRT timestamp drift in seconds (default: 0.05)",
    )
    return parser


def resolve_bilingual_paths(args: argparse.Namespace) -> tuple[str | None, str | None]:
    if args.bilingual_srt and (args.zh_srt or args.en_srt):
        die("use either --bilingual-srt or --zh-srt/--en-srt, not both")
    if args.bilingual_srt:
        return args.bilingual_srt[0], args.bilingual_srt[1]
    if bool(args.zh_srt) != bool(args.en_srt):
        die("bilingual SRT QA requires both --zh-srt and --en-srt")
    return args.zh_srt, args.en_srt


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
    fps = 30.0
    if video_streams:
        rate = video_streams[0].get("avg_frame_rate") or video_streams[0].get("r_frame_rate") or "30/1"
        try:
            num, den = str(rate).split("/")
            fps = float(num) / float(den or 1)
        except (TypeError, ValueError, ZeroDivisionError):
            fps = 30.0
        if fps <= 1e-3:
            fps = 30.0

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

    jitter_metrics: dict = {"enabled": False}
    if not args.skip_jitter and video_streams and width >= 16 and height >= 16:
        jitter_findings, jitter_metrics = analyze_background_jitter(
            video,
            width=width,
            height=height,
            fps=fps,
            duration=duration,
            max_seconds=args.jitter_seconds,
        )
        findings.extend(jitter_findings)

    zh_srt, en_srt = resolve_bilingual_paths(args)
    bilingual_metrics: dict = {"enabled": False}
    if zh_srt and en_srt:
        bilingual_metrics = check_bilingual_srt(zh_srt, en_srt, tolerance=args.srt_tolerance)
        bilingual_metrics["enabled"] = True
        for item in bilingual_metrics.get("findings") or []:
            findings.append(
                Finding(
                    code=str(item.get("code") or "bilingual_srt"),
                    severity=str(item.get("severity") or "critical"),
                    message=str(item.get("message") or "bilingual SRT check failed"),
                    time_sec=item.get("start"),
                    extra={
                        "cue_index": item.get("cue_index"),
                        "end": item.get("end"),
                        **(item.get("extra") or {}),
                    },
                )
            )

    critical = [item for item in findings if item.severity == "critical"]
    report = {
        "video": str(video),
        "result": "FAIL" if critical else "PASS",
        "duration_sec": duration,
        "resolution": f"{width}x{height}",
        "fps": fps,
        "audio_streams": len(audio_streams),
        "video_streams": len(video_streams),
        "loudness": loudness,
        "language": args.language,
        "skip_subtitles": args.skip_subtitles,
        "no_whisper": args.no_whisper,
        "no_ocr": args.no_ocr,
        "skip_jitter": args.skip_jitter,
        "jitter": jitter_metrics,
        "bilingual_srt": bilingual_metrics,
        "findings": [asdict(item) for item in findings],
        "critical_count": len(critical),
    }
    write_reports(out_dir, report)
    print(json.dumps({"result": report["result"], "critical_count": len(critical), "out": str(out_dir)}, indent=2))
    return 1 if critical else 0


if __name__ == "__main__":
    raise SystemExit(main())
