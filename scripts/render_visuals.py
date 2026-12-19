#!/usr/bin/env python3
"""FFmpeg + Pillow/Matplotlib visual builder for the YT- v2.1 skill suite.

Original MIT-compatible implementation. Modes:
  kenburns, static/hold, callout, sidebyside, card, concat

Ken Burns defaults to 8x lanczos-supersampled zoompan, then a lanczos
downscale to the delivery raster. Optional --engine pillow uses float-box
LANCZOS resize. Integer crop() is never used for pan/zoom frames.
"""

from __future__ import annotations

import argparse
import json
import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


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


def find_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
        Path("/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"),
        Path("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"),
    ]
    for path in candidates:
        if path.is_file():
            return ImageFont.truetype(str(path), size=size)
    return ImageFont.load_default()


def load_rgb(path: Path) -> Image.Image:
    if not path.is_file():
        die(f"image not found: {path}")
    image = Image.open(path)
    return image.convert("RGB")


def fit_cover(image: Image.Image, width: int, height: int) -> Image.Image:
    """Cover-fit with float-box LANCZOS resize. Never integer-crop a motion source."""
    src_w, src_h = image.size
    scale = max(width / src_w, height / src_h)
    new_w = max(width, int(math.ceil(src_w * scale)))
    new_h = max(height, int(math.ceil(src_h * scale)))
    resized = image.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - width) / 2.0
    top = (new_h - height) / 2.0
    return resized.resize(
        (width, height),
        Image.Resampling.LANCZOS,
        box=(left, top, left + width, top + height),
    )


def encode_still(image_path: Path, out: Path, duration: float, fps: int) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    run(
        [
            "ffmpeg",
            "-y",
            "-loop",
            "1",
            "-i",
            str(image_path),
            "-t",
            f"{duration:.4f}",
            "-r",
            str(fps),
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-movflags",
            "+faststart",
            str(out),
        ]
    )


def extract_frame(video: Path, timestamp: float, dest: Path) -> None:
    run(
        [
            "ffmpeg",
            "-y",
            "-ss",
            f"{timestamp:.4f}",
            "-i",
            str(video),
            "-frames:v",
            "1",
            str(dest),
        ]
    )


def kenburns_exprs(
    *,
    frames: int,
    zoom_end: float,
    direction: str,
    pan: str,
) -> tuple[str, str, str]:
    z_expr = f"min(1.0+{(zoom_end - 1.0) / max(frames - 1, 1):.8f}*on,{zoom_end:.6f})"
    if direction == "out":
        z_expr = f"max({zoom_end:.6f}-{(zoom_end - 1.0) / max(frames - 1, 1):.8f}*on,1.0)"
    x_expr = "iw/2-(iw/zoom/2)"
    y_expr = "ih/2-(ih/zoom/2)"
    if pan == "left":
        x_expr = f"(iw-iw/zoom)*on/{max(frames - 1, 1)}"
    elif pan == "right":
        x_expr = f"(iw-iw/zoom)*(1-on/{max(frames - 1, 1)})"
    return z_expr, x_expr, y_expr


def encode_rgb_frames(
    frames_iter,
    out: Path,
    width: int,
    height: int,
    fps: int,
    frame_count: int,
) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-s",
        f"{width}x{height}",
        "-r",
        str(fps),
        "-i",
        "-",
        "-frames:v",
        str(frame_count),
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-movflags",
        "+faststart",
        str(out),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    assert proc.stdin is not None
    written = 0
    try:
        for frame in frames_iter:
            if frame.size != (width, height):
                proc.kill()
                die(f"internal frame size {frame.size} != {(width, height)}")
            proc.stdin.write(frame.tobytes())
            written += 1
        proc.stdin.close()
    except BrokenPipeError:
        proc.stdin.close()
    stderr = proc.stderr.read().decode("utf-8", errors="replace") if proc.stderr else ""
    code = proc.wait()
    if code != 0:
        die(f"command failed ({code}): {' '.join(cmd)}\n{stderr.strip()}")
    if written != frame_count:
        die(f"wrote {written} frames, expected {frame_count}")


def kenburns_pillow_frames(
    image: Image.Image,
    width: int,
    height: int,
    frames: int,
    zoom_end: float,
    direction: str,
    pan: str,
):
    # Oversample the still so every output pixel is a float-box LANCZOS sample.
    prep_w = max(width + 2, int(math.ceil(width * zoom_end * 2)))
    prep_h = max(height + 2, int(math.ceil(height * zoom_end * 2)))
    prepared = fit_cover(image, prep_w, prep_h)
    for index in range(frames):
        t = index / max(frames - 1, 1)
        if direction == "out":
            zoom = zoom_end - (zoom_end - 1.0) * t
        else:
            zoom = 1.0 + (zoom_end - 1.0) * t
        win_w = prep_w / zoom
        win_h = prep_h / zoom
        max_left = max(0.0, prep_w - win_w)
        max_top = max(0.0, prep_h - win_h)
        if pan == "left":
            left = max_left * t
        elif pan == "right":
            left = max_left * (1.0 - t)
        else:
            left = max_left / 2.0
        top = max_top / 2.0
        yield prepared.resize(
            (width, height),
            Image.Resampling.LANCZOS,
            box=(left, top, left + win_w, top + win_h),
        )


def cmd_kenburns(args: argparse.Namespace) -> None:
    width, height = parse_resolution(args.aspect, args.width, args.height)
    fps = args.fps
    duration = args.duration
    if duration <= 0 or fps <= 0:
        die("duration and fps must be positive")
    frames = max(1, int(round(duration * fps)))
    src = Path(args.image)
    image = load_rgb(src)
    zoom_end = max(1.01, float(args.zoom))
    engine = args.engine
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    if engine == "pillow":
        encode_rgb_frames(
            kenburns_pillow_frames(
                image, width, height, frames, zoom_end, args.direction, args.pan
            ),
            out,
            width,
            height,
            fps,
            frames,
        )
        print(
            json.dumps(
                {
                    "mode": "kenburns",
                    "engine": "pillow",
                    "out": str(out),
                    "frames": frames,
                    "size": [width, height],
                }
            )
        )
        return

    supersample = int(args.supersample)
    if supersample < 6 or supersample > 8:
        die("--supersample must be 6, 7, or 8")
    # Run zoompan on a 6x-8x raster so integer steps become subpixels after
    # the lanczos downscale. Never emit zoompan at delivery resolution.
    ss_w = even(width * supersample)
    ss_h = even(height * supersample)
    prepared = fit_cover(image, ss_w, ss_h)
    z_expr, x_expr, y_expr = kenburns_exprs(
        frames=frames, zoom_end=zoom_end, direction=args.direction, pan=args.pan
    )
    vf = (
        f"scale={ss_w}:{ss_h}:flags=lanczos,"
        f"zoompan=z='{z_expr}':x='{x_expr}':y='{y_expr}':"
        f"d=1:s={ss_w}x{ss_h}:fps={fps},"
        f"scale={width}:{height}:flags=lanczos,"
        f"trim=end_frame={frames},setpts=PTS-STARTPTS,format=yuv420p"
    )

    with tempfile.TemporaryDirectory(prefix="kenburns_") as tmp:
        prepared_path = Path(tmp) / "prepared.png"
        prepared.save(prepared_path)
        run(
            [
                "ffmpeg",
                "-y",
                "-loop",
                "1",
                "-i",
                str(prepared_path),
                "-vf",
                vf,
                "-frames:v",
                str(frames),
                "-r",
                str(fps),
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                "-movflags",
                "+faststart",
                str(out),
            ]
        )
    print(
        json.dumps(
            {
                "mode": "kenburns",
                "engine": "ffmpeg",
                "supersample": supersample,
                "out": str(out),
                "frames": frames,
                "size": [width, height],
            }
        )
    )


def cmd_static(args: argparse.Namespace) -> None:
    width, height = parse_resolution(args.aspect, args.width, args.height)
    if args.duration <= 0 or args.fps <= 0:
        die("duration and fps must be positive")
    image = fit_cover(load_rgb(Path(args.image)), width, height)
    with tempfile.TemporaryDirectory(prefix="static_") as tmp:
        still = Path(tmp) / "hold.png"
        image.save(still)
        encode_still(still, Path(args.out), args.duration, args.fps)
    print(
        json.dumps(
            {
                "mode": "static",
                "out": args.out,
                "duration": args.duration,
                "size": [width, height],
            }
        )
    )


def draw_callout_box(
    image: Image.Image,
    box: tuple[int, int, int, int],
    *,
    label: str | None,
    thickness: int,
) -> Image.Image:
    canvas = image.copy()
    draw = ImageDraw.Draw(canvas)
    x1, y1, x2, y2 = box
    for offset in range(thickness):
        draw.rectangle((x1 - offset, y1 - offset, x2 + offset, y2 + offset), outline=(255, 214, 0))
    if label:
        font = find_font(max(18, image.size[1] // 28))
        pad = 8
        text_bbox = draw.textbbox((0, 0), label, font=font)
        tw, th = text_bbox[2] - text_bbox[0], text_bbox[3] - text_bbox[1]
        lx1 = x1
        ly1 = max(0, y1 - th - pad * 2 - 6)
        draw.rectangle((lx1, ly1, lx1 + tw + pad * 2, ly1 + th + pad * 2), fill=(255, 214, 0))
        draw.text((lx1 + pad, ly1 + pad), label, fill=(20, 20, 20), font=font)
    return canvas


def parse_box(raw: str, width: int, height: int) -> tuple[int, int, int, int]:
    parts = [p.strip() for p in raw.split(",")]
    if len(parts) != 4:
        die("--box must be x,y,w,h")
    values = [float(p) for p in parts]
    if all(0.0 <= v <= 1.0 for v in values):
        x, y, w, h = values
        x1 = int(round(x * width))
        y1 = int(round(y * height))
        x2 = int(round((x + w) * width))
        y2 = int(round((y + h) * height))
    else:
        x, y, w, h = values
        x1, y1, x2, y2 = int(x), int(y), int(x + w), int(y + h)
    x1 = max(0, min(width - 2, x1))
    y1 = max(0, min(height - 2, y1))
    x2 = max(x1 + 2, min(width, x2))
    y2 = max(y1 + 2, min(height, y2))
    return x1, y1, x2, y2


def cmd_callout(args: argparse.Namespace) -> None:
    width, height = parse_resolution(args.aspect, args.width, args.height)
    source = Path(args.input)
    with tempfile.TemporaryDirectory(prefix="callout_") as tmp:
        frame_path = Path(tmp) / "frame.png"
        if source.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".bmp"}:
            image = load_rgb(source)
        else:
            extract_frame(source, args.timestamp, frame_path)
            image = load_rgb(frame_path)
        fitted = fit_cover(image, width, height)
        box = parse_box(args.box, width, height)
        annotated = draw_callout_box(
            fitted, box, label=args.label, thickness=max(2, args.thickness)
        )
        if args.zoom > 1.0:
            x1, y1, x2, y2 = box
            cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
            crop_w = width / args.zoom
            crop_h = height / args.zoom
            left = float(max(0.0, min(width - crop_w, cx - crop_w / 2)))
            top = float(max(0.0, min(height - crop_h, cy - crop_h / 2)))
            annotated = annotated.resize(
                (width, height),
                Image.Resampling.LANCZOS,
                box=(left, top, left + crop_w, top + crop_h),
            )
            annotated = draw_callout_box(
                annotated,
                parse_box("0.18,0.18,0.64,0.64", width, height),
                label=args.label,
                thickness=max(2, args.thickness),
            )
        still = Path(tmp) / "callout.png"
        annotated.save(still)
        encode_still(still, Path(args.out), args.duration, args.fps)
    print(json.dumps({"mode": "callout", "out": args.out, "duration": args.duration}))


def cmd_sidebyside(args: argparse.Namespace) -> None:
    width, height = parse_resolution(args.aspect, args.width, args.height)
    left_w = even(width // 2)
    right_w = width - left_w
    left = fit_cover(load_rgb(Path(args.left)), left_w, height)
    right = fit_cover(load_rgb(Path(args.right)), right_w, height)
    canvas = Image.new("RGB", (width, height), (12, 12, 12))
    canvas.paste(left, (0, 0))
    canvas.paste(right, (left_w, 0))
    draw = ImageDraw.Draw(canvas)
    draw.line((left_w, 0, left_w, height), fill=(255, 214, 0), width=6)
    font = find_font(max(22, height // 24))
    for text, origin_x in ((args.left_label, 24), (args.right_label, left_w + 24)):
        if not text:
            continue
        bbox = draw.textbbox((0, 0), text, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        y = height - th - 36
        draw.rectangle((origin_x - 10, y - 8, origin_x + tw + 10, y + th + 8), fill=(0, 0, 0))
        draw.text((origin_x, y), text, fill=(255, 214, 0), font=font)
    with tempfile.TemporaryDirectory(prefix="sidebyside_") as tmp:
        still = Path(tmp) / "side.png"
        canvas.save(still)
        encode_still(still, Path(args.out), args.duration, args.fps)
    print(json.dumps({"mode": "sidebyside", "out": args.out}))


def cmd_card(args: argparse.Namespace) -> None:
    width, height = parse_resolution(args.aspect, args.width, args.height)
    if args.engine == "matplotlib":
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        fig = plt.figure(figsize=(width / 100, height / 100), dpi=100, facecolor="#10141c")
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_axis_off()
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.add_patch(plt.Rectangle((0.06, 0.12), 0.88, 0.76, fill=False, edgecolor="#ffd600", linewidth=4))
        ax.text(0.5, 0.70, args.title, ha="center", va="center", color="white", fontsize=28, wrap=True)
        ax.text(0.5, 0.46, args.value, ha="center", va="center", color="#ffd600", fontsize=64, fontweight="bold")
        if args.subtitle:
            ax.text(0.5, 0.26, args.subtitle, ha="center", va="center", color="#d0d5dd", fontsize=20)
        with tempfile.TemporaryDirectory(prefix="card_") as tmp:
            still = Path(tmp) / "card.png"
            fig.savefig(still, dpi=100, facecolor=fig.get_facecolor())
            plt.close(fig)
            image = fit_cover(load_rgb(still), width, height)
            image.save(still)
            encode_still(still, Path(args.out), args.duration, args.fps)
    else:
        canvas = Image.new("RGB", (width, height), (16, 20, 28))
        draw = ImageDraw.Draw(canvas)
        margin = int(min(width, height) * 0.08)
        draw.rectangle((margin, margin, width - margin, height - margin), outline=(255, 214, 0), width=6)
        title_font = find_font(max(28, height // 18))
        value_font = find_font(max(48, height // 8))
        sub_font = find_font(max(20, height // 28))
        draw.text((width / 2, height * 0.30), args.title, fill=(255, 255, 255), font=title_font, anchor="mm")
        draw.text((width / 2, height * 0.50), args.value, fill=(255, 214, 0), font=value_font, anchor="mm")
        if args.subtitle:
            draw.text((width / 2, height * 0.68), args.subtitle, fill=(208, 213, 221), font=sub_font, anchor="mm")
        with tempfile.TemporaryDirectory(prefix="card_") as tmp:
            still = Path(tmp) / "card.png"
            canvas.save(still)
            encode_still(still, Path(args.out), args.duration, args.fps)
    print(json.dumps({"mode": "card", "out": args.out, "engine": args.engine}))


def probe_video(path: Path) -> dict[str, float | int]:
    proc = run(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=width,height,r_frame_rate,duration",
            "-show_entries",
            "format=duration",
            "-of",
            "json",
            str(path),
        ]
    )
    data = json.loads(proc.stdout)
    stream = data["streams"][0]
    rate = stream.get("r_frame_rate", "30/1")
    num, den = rate.split("/")
    fps = float(num) / float(den or 1)
    duration = float(stream.get("duration") or data["format"]["duration"])
    return {
        "width": int(stream["width"]),
        "height": int(stream["height"]),
        "fps": fps,
        "duration": duration,
    }


def normalize_clip(src: Path, dst: Path, width: int, height: int, fps: int) -> float:
    run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(src),
            "-vf",
            f"scale={width}:{height}:force_original_aspect_ratio=decrease,"
            f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,fps={fps},format=yuv420p",
            "-an",
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            str(dst),
        ]
    )
    return float(probe_video(dst)["duration"])


def cmd_concat(args: argparse.Namespace) -> None:
    width, height = parse_resolution(args.aspect, args.width, args.height)
    clips = [Path(p) for p in args.clips]
    if len(clips) < 1:
        die("concat needs at least one clip")
    for clip in clips:
        if not clip.is_file():
            die(f"clip not found: {clip}")
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="concat_") as tmp:
        tmp_path = Path(tmp)
        normalized: list[Path] = []
        durations: list[float] = []
        for index, clip in enumerate(clips):
            dest = tmp_path / f"n{index:03d}.mp4"
            durations.append(normalize_clip(clip, dest, width, height, args.fps))
            normalized.append(dest)

        if args.transition == "cut" or len(normalized) == 1:
            list_file = tmp_path / "concat.txt"
            list_file.write_text("".join(f"file '{p.as_posix()}'\n" for p in normalized), encoding="utf-8")
            run(
                [
                    "ffmpeg",
                    "-y",
                    "-f",
                    "concat",
                    "-safe",
                    "0",
                    "-i",
                    str(list_file),
                    "-c:v",
                    "libx264",
                    "-pix_fmt",
                    "yuv420p",
                    "-movflags",
                    "+faststart",
                    str(out),
                ]
            )
        else:
            fade = min(args.fade, min(durations) / 3 if durations else args.fade)
            if fade <= 0:
                die("fade duration must be positive")
            inputs: list[str] = []
            for clip in normalized:
                inputs.extend(["-i", str(clip)])
            filters = []
            last = "[0:v]"
            timeline = durations[0]
            for index in range(1, len(normalized)):
                offset = max(0.0, timeline - fade)
                out_label = f"[v{index}]"
                filters.append(
                    f"{last}[{index}:v]xfade=transition=fade:duration={fade:.4f}:offset={offset:.4f}{out_label}"
                )
                last = out_label
                timeline = timeline + durations[index] - fade
            run(
                [
                    "ffmpeg",
                    "-y",
                    *inputs,
                    "-filter_complex",
                    ";".join(filters),
                    "-map",
                    last,
                    "-c:v",
                    "libx264",
                    "-pix_fmt",
                    "yuv420p",
                    "-movflags",
                    "+faststart",
                    str(out),
                ]
            )
    print(json.dumps({"mode": "concat", "out": str(out), "clips": len(clips), "transition": args.transition}))


def add_common_video_flags(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--out", required=True, help="Output MP4 path")
    parser.add_argument("--aspect", default="16:9", choices=["16:9", "9:16"])
    parser.add_argument("--width", type=int, default=None)
    parser.add_argument("--height", type=int, default=None)
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--duration", type=float, default=3.0)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Build copyright-safe visual clips with FFmpeg, Pillow, and Matplotlib."
    )
    sub = parser.add_subparsers(dest="mode", required=True)

    ken = sub.add_parser(
        "kenburns",
        help="Zero-jitter Ken Burns zoom/pan (8x supersampled zoompan or Pillow float-box)",
    )
    add_common_video_flags(ken)
    ken.add_argument("--image", required=True)
    ken.add_argument("--zoom", type=float, default=1.18, help="End zoom factor (default: 1.18)")
    ken.add_argument("--direction", choices=["in", "out"], default="in")
    ken.add_argument("--pan", choices=["center", "left", "right"], default="center")
    ken.add_argument(
        "--engine",
        choices=["ffmpeg", "pillow"],
        default="ffmpeg",
        help="ffmpeg = 6x-8x supersampled zoompan (default); pillow = float-box LANCZOS",
    )
    ken.add_argument(
        "--supersample",
        type=int,
        default=8,
        choices=[6, 7, 8],
        help="Supersample factor for --engine ffmpeg (default: 8)",
    )
    ken.set_defaults(func=cmd_kenburns)

    static = sub.add_parser("static", help="Rock-steady static hold clip (zero motion, zero jitter)")
    add_common_video_flags(static)
    static.add_argument("--image", required=True)
    static.set_defaults(func=cmd_static)

    hold = sub.add_parser("hold", help="Alias for static: rock-steady still clip")
    add_common_video_flags(hold)
    hold.add_argument("--image", required=True)
    hold.set_defaults(func=cmd_static)

    call = sub.add_parser("callout", help="Freeze-frame with yellow highlight/callout box")
    add_common_video_flags(call)
    call.add_argument("--input", required=True, help="Image or video path")
    call.add_argument("--box", default="0.25,0.25,0.50,0.40", help="x,y,w,h in pixels or 0-1 fractions")
    call.add_argument("--label", default=None)
    call.add_argument("--timestamp", type=float, default=0.0, help="Video timestamp for freeze-frame")
    call.add_argument("--thickness", type=int, default=6)
    call.add_argument("--zoom", type=float, default=1.0, help="Optional zoom factor around the box")
    call.set_defaults(func=cmd_callout)

    side = sub.add_parser("sidebyside", help="Side-by-side comparison with labels")
    add_common_video_flags(side)
    side.add_argument("--left", required=True)
    side.add_argument("--right", required=True)
    side.add_argument("--left-label", default="A")
    side.add_argument("--right-label", default="B")
    side.set_defaults(func=cmd_sidebyside)

    card = sub.add_parser("card", help="Infographic/stat card via Pillow or Matplotlib")
    add_common_video_flags(card)
    card.add_argument("--title", required=True)
    card.add_argument("--value", required=True)
    card.add_argument("--subtitle", default="")
    card.add_argument("--engine", choices=["pillow", "matplotlib"], default="pillow")
    card.set_defaults(func=cmd_card)

    concat = sub.add_parser("concat", help="Assemble clips with cut or fade transitions")
    concat.add_argument("--out", required=True)
    concat.add_argument("--aspect", default="16:9", choices=["16:9", "9:16"])
    concat.add_argument("--width", type=int, default=None)
    concat.add_argument("--height", type=int, default=None)
    concat.add_argument("--fps", type=int, default=30)
    concat.add_argument("--transition", choices=["cut", "fade"], default="cut")
    concat.add_argument("--fade", type=float, default=0.35)
    concat.add_argument("clips", nargs="+")
    concat.set_defaults(func=cmd_concat)
    return parser


def main(argv: list[str] | None = None) -> int:
    require_bin("ffmpeg")
    require_bin("ffprobe")
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
