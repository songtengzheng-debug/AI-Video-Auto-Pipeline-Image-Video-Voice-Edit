#!/usr/bin/env python3
"""Zero-dependency bilingual SRT QA for Traditional Chinese + English tracks.

Original MIT-compatible implementation for the YT- v2.3 skill suite.

Verifies that `<slug>.zh-Hant.srt` and `<slug>.en.srt` are valid UTF-8 SubRip
files with exact 1:1 cue counts, matching timestamps, no empty or placeholder
cues, and language-sane text. Uses only the Python standard library.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path


TIMESTAMP_TOLERANCE_SEC = 0.05
PLACEHOLDER_RE = re.compile(
    r"(?:\bTODO\b|\bTBD\b|\[untranslated\])",
    re.IGNORECASE,
)
TIMING_RE = re.compile(
    r"^\s*(\d{1,2}:\d{2}:\d{2}[,.]\d{1,3}|\d{1,2}:\d{2}[,.]\d{1,3})"
    r"\s*-->\s*"
    r"(\d{1,2}:\d{2}:\d{2}[,.]\d{1,3}|\d{1,2}:\d{2}[,.]\d{1,3})"
)
CJK_RE = re.compile(r"[\u3400-\u4DBF\u4E00-\u9FFF\uF900-\uFAFF]")
LATIN_RE = re.compile(r"[A-Za-z]")


@dataclass
class SrtCue:
    index: int
    start: float
    end: float
    text: str
    raw_index: str = ""


@dataclass
class Finding:
    code: str
    severity: str
    message: str
    cue_index: int | None = None
    start: float | None = None
    end: float | None = None
    extra: dict = field(default_factory=dict)


def parse_timestamp(value: str) -> float:
    cleaned = value.strip().replace(",", ".")
    parts = cleaned.split(":")
    if len(parts) == 3:
        hours, minutes, seconds = parts
        return int(hours) * 3600 + int(minutes) * 60 + float(seconds)
    if len(parts) == 2:
        minutes, seconds = parts
        return int(minutes) * 60 + float(seconds)
    raise ValueError(f"unsupported timestamp: {value}")


def format_timestamp(seconds: float) -> str:
    millis_total = int(round(max(0.0, seconds) * 1000.0))
    hours, rem = divmod(millis_total, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, millis = divmod(rem, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def _finding(
    code: str,
    message: str,
    *,
    cue_index: int | None = None,
    start: float | None = None,
    end: float | None = None,
    extra: dict | None = None,
) -> Finding:
    return Finding(
        code=code,
        severity="critical",
        message=message,
        cue_index=cue_index,
        start=start,
        end=end,
        extra=extra or {},
    )


def read_utf8(path: Path) -> tuple[str | None, Finding | None]:
    if not path.is_file():
        return None, _finding("srt_missing", f"SRT file not found: {path}", extra={"path": str(path)})
    try:
        raw = path.read_bytes()
    except OSError as exc:
        return None, _finding("srt_unreadable", f"could not read {path}: {exc}", extra={"path": str(path)})
    if raw.startswith(b"\xff\xfe") or raw.startswith(b"\xfe\xff"):
        return None, _finding(
            "srt_not_utf8",
            f"{path} is UTF-16; bilingual tracks must be UTF-8",
            extra={"path": str(path)},
        )
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        return None, _finding(
            "srt_not_utf8",
            f"{path} is not valid UTF-8: {exc}",
            extra={"path": str(path)},
        )
    return text, None


def parse_srt_text(text: str, *, path: Path) -> tuple[list[SrtCue], list[Finding]]:
    findings: list[Finding] = []
    normalized = text.replace("\r\n", "\n").replace("\r", "\n").strip()
    if not normalized:
        findings.append(_finding("srt_empty_file", f"{path} is empty", extra={"path": str(path)}))
        return [], findings

    blocks = re.split(r"\n\s*\n", normalized)
    cues: list[SrtCue] = []
    for block_no, block in enumerate(blocks, start=1):
        lines = [line.rstrip() for line in block.split("\n")]
        while lines and not lines[0].strip():
            lines.pop(0)
        while lines and not lines[-1].strip():
            lines.pop()
        if not lines:
            continue
        timing_idx = None
        for idx, line in enumerate(lines):
            if "-->" in line:
                timing_idx = idx
                break
        if timing_idx is None:
            findings.append(
                _finding(
                    "srt_parse_error",
                    f"{path} block {block_no} has no timestamp line",
                    extra={"path": str(path), "block": block_no, "preview": block[:80]},
                )
            )
            continue
        timing_line = lines[timing_idx].strip()
        match = TIMING_RE.match(timing_line)
        if not match:
            findings.append(
                _finding(
                    "srt_parse_error",
                    f"{path} block {block_no} has an invalid timestamp line: {timing_line}",
                    extra={"path": str(path), "block": block_no},
                )
            )
            continue
        try:
            start = parse_timestamp(match.group(1))
            end = parse_timestamp(match.group(2))
        except ValueError as exc:
            findings.append(
                _finding(
                    "srt_parse_error",
                    f"{path} block {block_no}: {exc}",
                    extra={"path": str(path), "block": block_no},
                )
            )
            continue
        raw_index = lines[0].strip() if timing_idx >= 1 else str(len(cues) + 1)
        try:
            cue_index = int(raw_index)
        except ValueError:
            cue_index = len(cues) + 1
            findings.append(
                _finding(
                    "srt_parse_error",
                    f"{path} block {block_no} has a non-integer cue index: {raw_index}",
                    cue_index=cue_index,
                    start=start,
                    end=end,
                    extra={"path": str(path), "block": block_no},
                )
            )
        text_lines = [line.strip() for line in lines[timing_idx + 1 :]]
        cue_text = "\n".join(text_lines).strip()
        cues.append(SrtCue(index=cue_index, start=start, end=end, text=cue_text, raw_index=raw_index))
    if not cues and not findings:
        findings.append(_finding("srt_no_cues", f"{path} parsed as UTF-8 but contained no cues", extra={"path": str(path)}))
    return cues, findings


def load_srt(path: Path) -> tuple[list[SrtCue], list[Finding]]:
    text, error = read_utf8(path)
    if error:
        return [], [error]
    assert text is not None
    return parse_srt_text(text, path=path)


def _check_track(label: str, path: Path, cues: list[SrtCue], findings: list[Finding]) -> None:
    prev: SrtCue | None = None
    for position, cue in enumerate(cues, start=1):
        if cue.index != position:
            findings.append(
                _finding(
                    "srt_index_gap",
                    f"{label} cue index {cue.index} at position {position} is not sequential",
                    cue_index=cue.index,
                    start=cue.start,
                    end=cue.end,
                    extra={"path": str(path), "position": position},
                )
            )
        duration = cue.end - cue.start
        if duration <= 0:
            findings.append(
                _finding(
                    "srt_non_positive_duration",
                    f"{label} cue {cue.index} has non-positive duration "
                    f"({format_timestamp(cue.start)} --> {format_timestamp(cue.end)})",
                    cue_index=cue.index,
                    start=cue.start,
                    end=cue.end,
                    extra={"path": str(path), "duration_sec": duration},
                )
            )
        if not cue.text.strip():
            findings.append(
                _finding(
                    "srt_empty_cue",
                    f"{label} cue {cue.index} is empty "
                    f"({format_timestamp(cue.start)} --> {format_timestamp(cue.end)})",
                    cue_index=cue.index,
                    start=cue.start,
                    end=cue.end,
                    extra={"path": str(path)},
                )
            )
        elif PLACEHOLDER_RE.search(cue.text):
            findings.append(
                _finding(
                    "srt_placeholder",
                    f"{label} cue {cue.index} contains placeholder text: {cue.text[:80]}",
                    cue_index=cue.index,
                    start=cue.start,
                    end=cue.end,
                    extra={"path": str(path)},
                )
            )
        if prev is not None:
            if cue.start + 1e-9 < prev.start:
                findings.append(
                    _finding(
                        "srt_not_monotonic",
                        f"{label} cue {cue.index} starts at {format_timestamp(cue.start)} "
                        f"before previous cue start {format_timestamp(prev.start)}",
                        cue_index=cue.index,
                        start=cue.start,
                        end=cue.end,
                        extra={"path": str(path), "previous_index": prev.index},
                    )
                )
            elif cue.start + TIMESTAMP_TOLERANCE_SEC < prev.end:
                findings.append(
                    _finding(
                        "srt_overlap",
                        f"{label} cue {cue.index} overlaps previous cue {prev.index} "
                        f"({format_timestamp(prev.end)} vs {format_timestamp(cue.start)})",
                        cue_index=cue.index,
                        start=cue.start,
                        end=cue.end,
                        extra={"path": str(path), "previous_index": prev.index},
                    )
                )
        prev = cue


def _language_sanity(zh_cues: list[SrtCue], en_cues: list[SrtCue], findings: list[Finding]) -> dict:
    zh_text = " ".join(cue.text for cue in zh_cues)
    en_text = " ".join(cue.text for cue in en_cues)
    zh_cjk_cues = sum(1 for cue in zh_cues if CJK_RE.search(cue.text))
    en_latin_cues = sum(1 for cue in en_cues if LATIN_RE.search(cue.text))
    zh_has_cjk = bool(CJK_RE.search(zh_text))
    en_has_latin = bool(LATIN_RE.search(en_text))
    metrics = {
        "zh_cjk_cues": zh_cjk_cues,
        "en_latin_cues": en_latin_cues,
        "zh_cue_count": len(zh_cues),
        "en_cue_count": len(en_cues),
        "zh_has_cjk": zh_has_cjk,
        "en_has_latin": en_has_latin,
    }
    if zh_cues and not zh_has_cjk:
        findings.append(
            _finding(
                "srt_language_zh",
                "zh-Hant.srt contains no CJK characters across cues",
                extra=metrics,
            )
        )
    if en_cues and not en_has_latin:
        findings.append(
            _finding(
                "srt_language_en",
                "en.srt contains no Latin letters across cues",
                extra=metrics,
            )
        )
    if zh_cues and zh_has_cjk and zh_cjk_cues * 2 < len(zh_cues):
        findings.append(
            _finding(
                "srt_language_zh",
                f"zh-Hant.srt has CJK in only {zh_cjk_cues}/{len(zh_cues)} cues",
                extra=metrics,
            )
        )
    if en_cues and en_has_latin and en_latin_cues * 2 < len(en_cues):
        findings.append(
            _finding(
                "srt_language_en",
                f"en.srt has Latin letters in only {en_latin_cues}/{len(en_cues)} cues",
                extra=metrics,
            )
        )
    return metrics


def check_bilingual_srt(
    zh_path: str | Path,
    en_path: str | Path,
    *,
    tolerance: float = TIMESTAMP_TOLERANCE_SEC,
) -> dict:
    zh_file = Path(zh_path)
    en_file = Path(en_path)
    findings: list[Finding] = []

    zh_cues, zh_findings = load_srt(zh_file)
    en_cues, en_findings = load_srt(en_file)
    findings.extend(zh_findings)
    findings.extend(en_findings)

    if zh_cues:
        _check_track("zh-Hant", zh_file, zh_cues, findings)
    if en_cues:
        _check_track("en", en_file, en_cues, findings)

    if zh_cues and en_cues and len(zh_cues) != len(en_cues):
        findings.append(
            _finding(
                "srt_cue_count_mismatch",
                f"cue count mismatch: zh-Hant has {len(zh_cues)} cues, en has {len(en_cues)} cues",
                extra={"zh_cues": len(zh_cues), "en_cues": len(en_cues)},
            )
        )

    pair_count = min(len(zh_cues), len(en_cues))
    max_start_drift = 0.0
    max_end_drift = 0.0
    for idx in range(pair_count):
        zh_cue = zh_cues[idx]
        en_cue = en_cues[idx]
        start_drift = abs(zh_cue.start - en_cue.start)
        end_drift = abs(zh_cue.end - en_cue.end)
        max_start_drift = max(max_start_drift, start_drift)
        max_end_drift = max(max_end_drift, end_drift)
        cue_index = zh_cue.index
        if start_drift > tolerance or end_drift > tolerance:
            findings.append(
                _finding(
                    "srt_timestamp_drift",
                    (
                        f"cue {cue_index} timestamp drift exceeds {tolerance:.2f}s: "
                        f"zh {format_timestamp(zh_cue.start)} --> {format_timestamp(zh_cue.end)} vs "
                        f"en {format_timestamp(en_cue.start)} --> {format_timestamp(en_cue.end)} "
                        f"(start Δ{start_drift:.3f}s, end Δ{end_drift:.3f}s)"
                    ),
                    cue_index=cue_index,
                    start=zh_cue.start,
                    end=zh_cue.end,
                    extra={
                        "en_index": en_cue.index,
                        "start_drift_sec": start_drift,
                        "end_drift_sec": end_drift,
                        "tolerance_sec": tolerance,
                    },
                )
            )

    language = _language_sanity(zh_cues, en_cues, findings)
    critical = [item for item in findings if item.severity == "critical"]
    return {
        "result": "FAIL" if critical else "PASS",
        "zh_srt": str(zh_file),
        "en_srt": str(en_file),
        "zh_cue_count": len(zh_cues),
        "en_cue_count": len(en_cues),
        "tolerance_sec": tolerance,
        "max_start_drift_sec": max_start_drift,
        "max_end_drift_sec": max_end_drift,
        "language": language,
        "findings": [asdict(item) for item in findings],
        "critical_count": len(critical),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Validate a Traditional Chinese + English SRT pair for 1:1 cue counts, "
            "timestamp alignment, empty/placeholder cues, and language sanity."
        )
    )
    parser.add_argument("--zh-srt", help="Traditional Chinese .srt path")
    parser.add_argument("--en-srt", help="English .srt path")
    parser.add_argument(
        "--bilingual-srt",
        nargs=2,
        metavar=("ZH_SRT", "EN_SRT"),
        help="Pair of SRT paths: zh-Hant then en",
    )
    parser.add_argument(
        "--tolerance",
        type=float,
        default=TIMESTAMP_TOLERANCE_SEC,
        help="Maximum allowed start/end drift in seconds (default: 0.05)",
    )
    parser.add_argument("--json-out", help="Optional path to write the structured report")
    return parser


def resolve_pair(args: argparse.Namespace) -> tuple[Path, Path]:
    if args.bilingual_srt and (args.zh_srt or args.en_srt):
        raise SystemExit("error: use either --bilingual-srt or --zh-srt/--en-srt, not both")
    if args.bilingual_srt:
        return Path(args.bilingual_srt[0]), Path(args.bilingual_srt[1])
    if not args.zh_srt or not args.en_srt:
        raise SystemExit("error: provide --zh-srt and --en-srt, or --bilingual-srt ZH EN")
    return Path(args.zh_srt), Path(args.en_srt)


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    zh_path, en_path = resolve_pair(args)
    report = check_bilingual_srt(zh_path, en_path, tolerance=args.tolerance)
    payload = json.dumps(report, indent=2, ensure_ascii=False)
    print(payload)
    if args.json_out:
        out = Path(args.json_out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(payload + "\n", encoding="utf-8")
    return 0 if report["result"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
