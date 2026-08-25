#!/usr/bin/env python3
"""Create a reproducible render manifest for local H3, Grok, or 即梦."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys
import uuid


def hash_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest().upper()


def file_record(value: str) -> dict:
    path = Path(value).expanduser().resolve()
    record = {"path": str(path), "exists": path.exists()}
    if path.exists() and path.is_file():
        record.update({"bytes": path.stat().st_size, "sha256": hash_file(path)})
    return record


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True)
    parser.add_argument("--engine", required=True, choices=("local-h3", "grok-imagine", "jimeng"))
    parser.add_argument("--mode", default="i2va", choices=("t2va", "i2va", "fl2va", "l2va", "ref2va"))
    parser.add_argument("--prompt", required=True, help="Prompt text file")
    parser.add_argument("--reference", action="append", default=[], help="Reference file; repeat as needed")
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--height", type=int, default=720)
    parser.add_argument("--duration", type=float, default=10.0)
    parser.add_argument("--fps", type=float, default=24.0)
    parser.add_argument("--audio", choices=("on", "off"), default="on")
    parser.add_argument("--steps", type=int)
    parser.add_argument("--turbo", action="store_true")
    parser.add_argument("--seed", type=int)
    parser.add_argument("--cost-value", type=float)
    parser.add_argument("--cost-currency", default="USD")
    parser.add_argument("--cost-basis", help="For example electricity, credits, or monthly allocation")
    parser.add_argument("--output", help="Output manifest path; prints JSON when omitted")
    args = parser.parse_args()

    prompt = file_record(args.prompt)
    missing = [item["path"] for item in [prompt, *[file_record(x) for x in args.reference]] if not item["exists"]]
    references = [file_record(value) for value in args.reference]
    if missing:
        print(json.dumps({"ok": False, "missing": missing}, indent=2), file=sys.stderr)
        return 2

    manifest = {
        "schema_version": "1.0",
        "render_id": str(uuid.uuid4()),
        "created_at": datetime.now(timezone.utc).isoformat(),
        "project": args.project,
        "engine": args.engine,
        "mode": args.mode,
        "delivery": {
            "width": args.width,
            "height": args.height,
            "duration_seconds": args.duration,
            "fps": args.fps,
            "audio": args.audio == "on",
        },
        "generation": {
            "steps": args.steps,
            "turbo": args.turbo,
            "seed": args.seed,
        },
        "prompt": prompt,
        "references": references,
        "cost": {
            "value": args.cost_value,
            "currency": args.cost_currency,
            "basis": args.cost_basis,
            "status": "measured" if args.cost_value is not None else "pending",
        },
        "result": {
            "job_id": None,
            "master_path": None,
            "normalized_720p_path": None,
            "runtime_seconds": None,
            "retries": 0,
        },
    }

    rendered = json.dumps(manifest, indent=2, ensure_ascii=False)
    if args.output:
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
