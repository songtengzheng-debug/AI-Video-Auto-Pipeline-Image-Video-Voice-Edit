#!/usr/bin/env python3
"""Mix narration with copyright-free BGM using auto-ducking and two-pass loudnorm.

Original MIT-compatible implementation for the YT- v3.1 skill suite.
Requires ffmpeg and ffprobe on PATH.

v3.1 adds --bed-out so every mix also archives a clean bgm_sfx_only.wav
(music + SFX, no narration) for later foreign-language dub upgrades.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


LUFS_MIN = -18.0
LUFS_MAX = -14.0
DEFAULT_LUFS = -16.0


def die(message: str, code: int = 1) -> None:
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(code)


def require_bin(name: str) -> str:
    path = shutil.which(name)
    if not path:
        die(f"{name} not found on PATH")
    return path


def run(cmd: list[str], *, check: bool = True) -> subprocess.CompletedProcess[str]:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if check and proc.returncode != 0:
        detail = (proc.stderr or proc.stdout or "").strip()
        die(f"command failed ({proc.returncode}): {' '.join(cmd)}\n{detail}")
    return proc


def probe_duration(path: Path) -> float:
    proc = run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ]
    )
    try:
        return float(proc.stdout.strip())
    except ValueError:
        die(f"could not read duration of {path}")
        return 0.0


def parse_loudnorm_json(stderr: str) -> dict[str, str]:
    match = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", stderr, re.DOTALL)
    if not match:
        die("loudnorm first pass did not return measurement JSON")
    data = json.loads(match.group(0))
    required = ("input_i", "input_tp", "input_lra", "input_thresh", "target_offset")
    missing = [key for key in required if key not in data]
    if missing:
        die(f"loudnorm JSON missing keys: {', '.join(missing)}")
    return data


def parse_sfx_spec(spec: str) -> tuple[Path, float]:
    if "@" in spec:
        path_text, offset_text = spec.rsplit("@", 1)
        try:
            offset = float(offset_text)
        except ValueError:
            die(f"invalid --sfx offset in {spec!r}; use path or path@seconds")
        if offset < 0:
            die(f"--sfx offset must be >= 0: {spec}")
        return Path(path_text), offset
    return Path(spec), 0.0


def stereo_format(sample_rate: int) -> str:
    return f"aformat=sample_fmts=fltp:sample_rates={sample_rate}:channel_layouts=stereo"


def build_bed(
    bgm: Path,
    bed_wav: Path,
    *,
    duration: float,
    bgm_volume: float,
    sample_rate: int,
    sfx_specs: list[str],
) -> None:
    if duration <= 0:
        die("bed duration must be positive")

    cmd: list[str] = [
        "ffmpeg",
        "-y",
        "-stream_loop",
        "-1",
        "-i",
        str(bgm),
    ]
    parsed_sfx: list[tuple[Path, float]] = []
    for spec in sfx_specs:
        path, offset = parse_sfx_spec(spec)
        if not path.is_file():
            die(f"sfx not found: {path}")
        parsed_sfx.append((path, offset))
        cmd.extend(["-i", str(path)])

    filters = [
        f"[0:a]{stereo_format(sample_rate)},volume={bgm_volume},atrim=0:{duration:.4f},"
        f"asetpts=PTS-STARTPTS[bgm]"
    ]
    mix_labels = ["[bgm]"]
    for index, (_path, offset) in enumerate(parsed_sfx, start=1):
        delay_ms = int(round(offset * 1000))
        label = f"sfx{index}"
        filters.append(
            f"[{index}:a]{stereo_format(sample_rate)},adelay={delay_ms}|{delay_ms},"
            f"apad=whole_dur={duration:.4f},atrim=0:{duration:.4f},asetpts=PTS-STARTPTS[{label}]"
        )
        mix_labels.append(f"[{label}]")

    if len(mix_labels) == 1:
        filters.append("[bgm]anull[bed]")
    else:
        filters.append(
            f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=first:"
            f"dropout_transition=0:normalize=0[bed]"
        )

    cmd.extend(
        [
            "-filter_complex",
            ";".join(filters),
            "-map",
            "[bed]",
            "-t",
            f"{duration:.4f}",
            "-c:a",
            "pcm_s16le",
            str(bed_wav),
        ]
    )
    run(cmd)


def mix_with_ducking(
    narration: Path,
    bed: Path,
    mixed_wav: Path,
    *,
    duck_threshold: float,
    duck_ratio: float,
    sample_rate: int,
    duration: float | None = None,
) -> None:
    narr_duration = probe_duration(narration)
    if narr_duration <= 0:
        die("narration duration must be positive")
    target = duration if duration and duration > 0 else narr_duration

    filter_complex = (
        f"[0:a]{stereo_format(sample_rate)},apad=whole_dur={target:.4f},"
        f"atrim=0:{target:.4f},asetpts=PTS-STARTPTS,asplit=2[narr][sc];"
        f"[1:a]{stereo_format(sample_rate)},apad=whole_dur={target:.4f},"
        f"atrim=0:{target:.4f},asetpts=PTS-STARTPTS[bed];"
        f"[bed][sc]sidechaincompress=threshold={duck_threshold}:ratio={duck_ratio}:"
        f"attack=20:release=280:makeup=1:knee=2.5:detection=rms[ducked];"
        f"[narr][ducked]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[mix]"
    )
    run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(narration),
            "-i",
            str(bed),
            "-filter_complex",
            filter_complex,
            "-map",
            "[mix]",
            "-t",
            f"{target:.4f}",
            "-c:a",
            "pcm_s16le",
            str(mixed_wav),
        ]
    )


def two_pass_loudnorm(
    src: Path,
    dst: Path,
    *,
    target_lufs: float,
    true_peak: float,
    lra: float,
    sample_rate: int,
) -> dict[str, str]:
    first = run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(src),
            "-af",
            f"loudnorm=I={target_lufs}:TP={true_peak}:LRA={lra}:print_format=json",
            "-f",
            "null",
            "-",
        ]
    )
    measured = parse_loudnorm_json(first.stderr)
    loudnorm = (
        f"loudnorm=I={target_lufs}:TP={true_peak}:LRA={lra}:"
        f"measured_I={measured['input_i']}:"
        f"measured_TP={measured['input_tp']}:"
        f"measured_LRA={measured['input_lra']}:"
        f"measured_thresh={measured['input_thresh']}:"
        f"offset={measured['target_offset']}:"
        f"linear=true:print_format=summary"
    )
    suffix = dst.suffix.lower()
    audio_codec = "pcm_s16le" if suffix in {".wav", ".wave"} else "aac"
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(src),
        "-af",
        loudnorm,
        "-ar",
        str(sample_rate),
        "-c:a",
        audio_codec,
    ]
    if audio_codec == "aac":
        cmd.extend(["-b:a", "192k"])
    cmd.append(str(dst))
    run(cmd)
    return measured


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Mix narration with copyright-free BGM using FFmpeg sidechaincompress "
            "auto-ducking and two-pass loudnorm (default -16 LUFS, range -14 to -18). "
            "Pass --bed-out to archive bgm_sfx_only.wav for later dub upgrades."
        )
    )
    parser.add_argument("--narration", required=True, help="Narration audio/video path")
    parser.add_argument("--bgm", required=True, help="Copyright-free background music path")
    parser.add_argument("--out", required=True, help="Output mix path (.wav, .m4a, .mp3, .aac)")
    parser.add_argument(
        "--bed-out",
        default=None,
        help="Write music+SFX bed without narration (archive as bgm_sfx_only.wav)",
    )
    parser.add_argument(
        "--sfx",
        action="append",
        default=[],
        help="Optional SFX path, or path@seconds. Repeatable. Mixed into the bed and the final mix.",
    )
    parser.add_argument(
        "--lufs",
        type=float,
        default=DEFAULT_LUFS,
        help="Integrated loudness target in LUFS (default: -16, allowed: -14 to -18)",
    )
    parser.add_argument(
        "--bgm-volume",
        type=float,
        default=0.18,
        help="BGM linear volume before ducking (default: 0.18)",
    )
    parser.add_argument(
        "--duck-threshold",
        type=float,
        default=0.03,
        help="sidechaincompress threshold (default: 0.03)",
    )
    parser.add_argument(
        "--duck-ratio",
        type=float,
        default=8.0,
        help="sidechaincompress ratio (default: 8)",
    )
    parser.add_argument(
        "--true-peak",
        type=float,
        default=-1.5,
        help="loudnorm true-peak ceiling in dBTP (default: -1.5)",
    )
    parser.add_argument(
        "--lra",
        type=float,
        default=11.0,
        help="loudnorm loudness range target (default: 11)",
    )
    parser.add_argument(
        "--sample-rate",
        type=int,
        default=48000,
        help="Output sample rate (default: 48000)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    require_bin("ffmpeg")
    require_bin("ffprobe")
    args = build_parser().parse_args(argv)

    if not (LUFS_MIN <= args.lufs <= LUFS_MAX):
        die(f"--lufs must be between {LUFS_MIN} and {LUFS_MAX}")
    if args.bgm_volume <= 0:
        die("--bgm-volume must be positive")

    narration = Path(args.narration)
    bgm = Path(args.bgm)
    out = Path(args.out)
    if not narration.is_file():
        die(f"narration not found: {narration}")
    if not bgm.is_file():
        die(f"bgm not found: {bgm}")
    out.parent.mkdir(parents=True, exist_ok=True)

    duration = probe_duration(narration)
    bed_out = Path(args.bed_out) if args.bed_out else None
    if bed_out:
        bed_out.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="mix_audio_") as tmp:
        bed = Path(tmp) / "bgm_sfx_only.wav"
        mixed = Path(tmp) / "mixed.wav"
        build_bed(
            bgm,
            bed,
            duration=duration,
            bgm_volume=args.bgm_volume,
            sample_rate=args.sample_rate,
            sfx_specs=args.sfx,
        )
        if bed_out:
            shutil.copy2(bed, bed_out)
        mix_with_ducking(
            narration,
            bed,
            mixed,
            duck_threshold=args.duck_threshold,
            duck_ratio=args.duck_ratio,
            sample_rate=args.sample_rate,
            duration=duration,
        )
        measured = two_pass_loudnorm(
            mixed,
            out,
            target_lufs=args.lufs,
            true_peak=args.true_peak,
            lra=args.lra,
            sample_rate=args.sample_rate,
        )

    payload = {
        "out": str(out),
        "target_lufs": args.lufs,
        "first_pass_input_i": measured.get("input_i"),
        "duration_sec": probe_duration(out),
    }
    if bed_out:
        payload["bed_out"] = str(bed_out)
        payload["bed_duration_sec"] = probe_duration(bed_out)
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
