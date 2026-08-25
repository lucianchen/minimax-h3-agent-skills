#!/usr/bin/env python3
"""Inspect an MP4 and optionally enforce delivery dimensions, duration, and FPS."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video")
    parser.add_argument("--width", type=int)
    parser.add_argument("--height", type=int)
    parser.add_argument("--duration", type=float)
    parser.add_argument("--fps", type=float)
    parser.add_argument("--duration-tolerance", type=float, default=0.25)
    parser.add_argument("--fps-tolerance", type=float, default=0.05)
    parser.add_argument("--output", help="Optional JSON report path")
    args = parser.parse_args()

    try:
        import av  # type: ignore
    except ImportError:
        print("PyAV is required: install package 'av' or run with a ComfyUI Python that includes it.", file=sys.stderr)
        return 3

    path = Path(args.video).expanduser().resolve()
    if not path.exists():
        print(f"Video not found: {path}", file=sys.stderr)
        return 2

    container = av.open(str(path))
    video_streams = [stream for stream in container.streams if stream.type == "video"]
    audio_streams = [stream for stream in container.streams if stream.type == "audio"]
    if not video_streams:
        print(json.dumps({"ok": False, "error": "no video stream"}, indent=2))
        return 1

    stream = video_streams[0]
    fps = float(stream.average_rate) if stream.average_rate else None
    if stream.duration is not None and stream.time_base is not None:
        duration = float(stream.duration * stream.time_base)
    elif container.duration is not None:
        duration = float(container.duration / av.time_base)
    else:
        duration = None

    report = {
        "path": str(path),
        "bytes": path.stat().st_size,
        "video": {
            "codec": stream.codec_context.name,
            "width": stream.width,
            "height": stream.height,
            "fps": fps,
            "frames": stream.frames,
            "duration_seconds": duration,
        },
        "audio": [
            {
                "codec": audio.codec_context.name,
                "sample_rate": audio.codec_context.sample_rate,
                "channels": audio.codec_context.channels,
            }
            for audio in audio_streams
        ],
        "checks": [],
    }

    def check(name: str, ok: bool, expected, actual) -> None:
        report["checks"].append({"name": name, "ok": bool(ok), "expected": expected, "actual": actual})

    if args.width is not None:
        check("width", stream.width == args.width, args.width, stream.width)
    if args.height is not None:
        check("height", stream.height == args.height, args.height, stream.height)
    if args.duration is not None:
        check(
            "duration",
            duration is not None and abs(duration - args.duration) <= args.duration_tolerance,
            args.duration,
            duration,
        )
    if args.fps is not None:
        check("fps", fps is not None and abs(fps - args.fps) <= args.fps_tolerance, args.fps, fps)

    report["ok"] = all(item["ok"] for item in report["checks"]) if report["checks"] else True
    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    if args.output:
        output = Path(args.output).expanduser().resolve()
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
