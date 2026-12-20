#!/usr/bin/env python3
"""Render a self-contained HTML/SVG/GSAP/Canvas scene to a 30fps MP4.

Original MIT-compatible implementation for the YT- v3.1 skill suite.
Requires Playwright, a Chromium-family browser, and FFmpeg/ffprobe on PATH.

The scene must expose a deterministic clock:
  window.seekToTime(t)  or  window.render(t)
and should set window.SCENE_DURATION when --duration is omitted.

Capture is frame-accurate: each screenshot is taken after seeking to t = i / fps.
No wall-clock requestAnimationFrame accumulation is used for the export.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import quote


RESOLUTIONS = {
    "16:9": (1920, 1080),
    "9:16": (1080, 1920),
}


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


def even(value: int) -> int:
    return value if value % 2 == 0 else value - 1


def parse_resolution(aspect: str, width: int | None, height: int | None) -> tuple[int, int]:
    if width and height:
        return even(width), even(height)
    if aspect not in RESOLUTIONS:
        die("--aspect must be 16:9 or 9:16")
    return RESOLUTIONS[aspect]


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:  # noqa: A003
        return


def start_server(directory: Path) -> tuple[ThreadingHTTPServer, str]:
    handler = lambda *args, **kwargs: QuietHandler(*args, directory=str(directory), **kwargs)
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    host, port = server.server_address[:2]
    return server, f"http://{host}:{port}"


def launch_browser(playwright):  # type: ignore[no-untyped-def]
    try:
        return playwright.chromium.launch(headless=True)
    except Exception as chromium_error:
        try:
            return playwright.chromium.launch(headless=True, channel="chrome")
        except Exception as chrome_error:
            die(
                "could not launch Chromium or Chrome via Playwright. "
                "Install with: python3 -m pip install playwright && python3 -m playwright install chromium. "
                f"chromium error: {chromium_error}; chrome error: {chrome_error}"
            )
            raise


SEEK_BOOTSTRAP = """
() => {
  const seek = window.seekToTime || window.render;
  if (typeof seek !== 'function') {
    return { ok: false, reason: 'missing seekToTime/render' };
  }
  window.__ytSeek = (t) => { seek(t); };
  const duration = Number(window.SCENE_DURATION);
  return {
    ok: true,
    duration: Number.isFinite(duration) && duration > 0 ? duration : null,
  };
}
"""


def capture_frames(
    html_path: Path,
    frames_dir: Path,
    *,
    width: int,
    height: int,
    fps: int,
    duration: float | None,
    timeout_ms: int,
) -> float:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        die(
            "Playwright is not installed. Run: python3 -m pip install playwright && "
            "python3 -m playwright install chromium"
        )

    server, origin = start_server(html_path.parent)
    page_url = f"{origin}/{quote(html_path.name)}"
    frames_dir.mkdir(parents=True, exist_ok=True)

    try:
        with sync_playwright() as playwright:
            browser = launch_browser(playwright)
            page = browser.new_page(
                viewport={"width": width, "height": height},
                device_scale_factor=1,
            )
            page.goto(page_url, wait_until="load", timeout=timeout_ms)
            page.evaluate("async () => { if (document.fonts) await document.fonts.ready; }")
            info = page.evaluate(SEEK_BOOTSTRAP)
            if not info or not info.get("ok"):
                browser.close()
                die(
                    "HTML scene must define window.seekToTime(t) or window.render(t) "
                    "so frames can be captured from absolute time"
                )
            scene_duration = duration if duration and duration > 0 else info.get("duration")
            if not scene_duration:
                browser.close()
                die("pass --duration or set window.SCENE_DURATION in the HTML scene")

            frame_count = max(1, int(round(float(scene_duration) * fps)))
            for index in range(frame_count):
                timestamp = index / float(fps)
                page.evaluate("(t) => window.__ytSeek(t)", timestamp)
                page.screenshot(
                    path=str(frames_dir / f"frame_{index:06d}.png"),
                    type="png",
                    animations="disabled",
                )
            browser.close()
            return float(scene_duration)
    finally:
        server.shutdown()
        server.server_close()


def encode_mp4(frames_dir: Path, out: Path, *, fps: int) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    run(
        [
            "ffmpeg",
            "-y",
            "-framerate",
            str(fps),
            "-i",
            str(frames_dir / "frame_%06d.png"),
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-crf",
            "16",
            "-preset",
            "medium",
            "-movflags",
            "+faststart",
            str(out),
        ]
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Render a self-contained HTML/SVG/GSAP/Canvas animation to a smooth "
            "30fps MP4 via headless Chromium/Playwright + FFmpeg. $0 stack only."
        )
    )
    parser.add_argument("--html", required=True, help="Self-contained HTML scene path")
    parser.add_argument("--out", required=True, help="Output MP4 path")
    parser.add_argument("--duration", type=float, default=None, help="Seconds; else window.SCENE_DURATION")
    parser.add_argument("--fps", type=int, default=30, help="Frames per second (default: 30)")
    parser.add_argument("--aspect", default="16:9", choices=["16:9", "9:16"])
    parser.add_argument("--width", type=int, default=None)
    parser.add_argument("--height", type=int, default=None)
    parser.add_argument(
        "--keep-frames",
        default=None,
        help="Optional directory to keep lossless PNG frames",
    )
    parser.add_argument("--timeout-ms", type=int, default=30000)
    return parser


def main(argv: list[str] | None = None) -> int:
    require_bin("ffmpeg")
    require_bin("ffprobe")
    args = build_parser().parse_args(argv)

    html_path = Path(args.html).resolve()
    if not html_path.is_file():
        die(f"html scene not found: {html_path}")
    if args.fps <= 0:
        die("--fps must be positive")
    if args.duration is not None and args.duration <= 0:
        die("--duration must be positive")

    width, height = parse_resolution(args.aspect, args.width, args.height)
    out = Path(args.out)

    if args.keep_frames:
        frames_dir = Path(args.keep_frames)
        frames_dir.mkdir(parents=True, exist_ok=True)
        duration = capture_frames(
            html_path,
            frames_dir,
            width=width,
            height=height,
            fps=args.fps,
            duration=args.duration,
            timeout_ms=args.timeout_ms,
        )
        encode_mp4(frames_dir, out, fps=args.fps)
    else:
        with tempfile.TemporaryDirectory(prefix="html_scene_") as tmp:
            frames_dir = Path(tmp)
            duration = capture_frames(
                html_path,
                frames_dir,
                width=width,
                height=height,
                fps=args.fps,
                duration=args.duration,
                timeout_ms=args.timeout_ms,
            )
            encode_mp4(frames_dir, out, fps=args.fps)

    print(
        json.dumps(
            {
                "out": str(out),
                "html": str(html_path),
                "width": width,
                "height": height,
                "fps": args.fps,
                "duration_sec": duration,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
