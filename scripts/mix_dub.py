#!/usr/bin/env python3
"""Mix a free foreign-language TTS dub onto an archived bgm_sfx_only.wav stem.

Original MIT-compatible implementation for the YT- v3.1 skill suite.
Requires ffmpeg and ffprobe on PATH.

Use this only for the Top-3 high-RPM upgrade loop: replace YouTube Auto-Dubbing
on a winning video's strongest foreign languages with a pacing-matched
edge-tts / kokoro-tts track mixed onto the clean music+SFX stem.
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from mix_audio import (
    DEFAULT_LUFS,
    LUFS_MAX,
    LUFS_MIN,
    die,
    mix_with_ducking,
    probe_duration,
    require_bin,
    run,
    two_pass_loudnorm,
)


ATEMPO_MIN = 0.90
ATEMPO_MAX = 1.10


def atempo_filter(ratio: float) -> str:
    # FFmpeg atempo accepts 0.5–2.0 per stage. Stay inside the conservative dub window.
    if not (ATEMPO_MIN <= ratio <= ATEMPO_MAX):
        die(
            f"pacing ratio {ratio:.4f} is outside {ATEMPO_MIN:.2f}–{ATEMPO_MAX:.2f}; "
            "rewrite or re-TTS instead of stretching the voice"
        )
    return f"atempo={ratio:.6f}"


def prepare_narration(
    src: Path,
    dst: Path,
    *,
    target_duration: float,
    sample_rate: int,
    match_pacing: bool,
) -> dict[str, float]:
    src_duration = probe_duration(src)
    if src_duration <= 0:
        die("dub narration duration must be positive")
    if target_duration <= 0:
        die("target duration must be positive")

    filters = [
        f"aformat=sample_fmts=fltp:sample_rates={sample_rate}:channel_layouts=stereo"
    ]
    applied_ratio = 1.0
    working_duration = src_duration

    if match_pacing:
        ratio = src_duration / target_duration
        if abs(src_duration - target_duration) > 0.05:
            filters.append(atempo_filter(ratio))
            applied_ratio = ratio
            working_duration = target_duration

    filters.append(f"apad=whole_dur={target_duration:.4f}")
    filters.append(f"atrim=0:{target_duration:.4f}")
    filters.append("asetpts=PTS-STARTPTS")

    run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(src),
            "-af",
            ",".join(filters),
            "-c:a",
            "pcm_s16le",
            str(dst),
        ]
    )
    return {
        "source_duration_sec": src_duration,
        "target_duration_sec": target_duration,
        "atempo_ratio": applied_ratio,
        "prepared_duration_sec": working_duration,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Mix a free foreign-language TTS dub onto bgm_sfx_only.wav with ducking "
            "and two-pass loudnorm. Output length matches --duration so YouTube Studio "
            "can accept the audio track."
        )
    )
    parser.add_argument("--narration", required=True, help="Foreign-language TTS wav/mp3")
    parser.add_argument(
        "--bed",
        required=True,
        help="Archived music+SFX stem without narration (bgm_sfx_only.wav)",
    )
    parser.add_argument("--out", required=True, help="Dubbed mix path (.wav, .m4a, .mp3, .aac)")
    parser.add_argument(
        "--duration",
        type=float,
        default=None,
        help="Target duration in seconds (default: bed duration; match the published video)",
    )
    parser.add_argument(
        "--match-pacing",
        action="store_true",
        help="Time-stretch the TTS within 0.90–1.10 so it tracks the picture",
    )
    parser.add_argument("--lufs", type=float, default=DEFAULT_LUFS)
    parser.add_argument("--duck-threshold", type=float, default=0.03)
    parser.add_argument("--duck-ratio", type=float, default=8.0)
    parser.add_argument("--true-peak", type=float, default=-1.5)
    parser.add_argument("--lra", type=float, default=11.0)
    parser.add_argument("--sample-rate", type=int, default=48000)
    return parser


def main(argv: list[str] | None = None) -> int:
    require_bin("ffmpeg")
    require_bin("ffprobe")
    args = build_parser().parse_args(argv)

    if not (LUFS_MIN <= args.lufs <= LUFS_MAX):
        die(f"--lufs must be between {LUFS_MIN} and {LUFS_MAX}")

    narration = Path(args.narration)
    bed = Path(args.bed)
    out = Path(args.out)
    if not narration.is_file():
        die(f"narration not found: {narration}")
    if not bed.is_file():
        die(f"bed not found: {bed}")
    out.parent.mkdir(parents=True, exist_ok=True)

    bed_duration = probe_duration(bed)
    target = args.duration if args.duration and args.duration > 0 else bed_duration

    with tempfile.TemporaryDirectory(prefix="mix_dub_") as tmp:
        prepared = Path(tmp) / "dub_narration.wav"
        mixed = Path(tmp) / "mixed.wav"
        pacing = prepare_narration(
            narration,
            prepared,
            target_duration=target,
            sample_rate=args.sample_rate,
            match_pacing=args.match_pacing,
        )
        mix_with_ducking(
            prepared,
            bed,
            mixed,
            duck_threshold=args.duck_threshold,
            duck_ratio=args.duck_ratio,
            sample_rate=args.sample_rate,
            duration=target,
        )
        measured = two_pass_loudnorm(
            mixed,
            out,
            target_lufs=args.lufs,
            true_peak=args.true_peak,
            lra=args.lra,
            sample_rate=args.sample_rate,
        )

    print(
        json.dumps(
            {
                "out": str(out),
                "target_lufs": args.lufs,
                "first_pass_input_i": measured.get("input_i"),
                "duration_sec": probe_duration(out),
                **pacing,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
