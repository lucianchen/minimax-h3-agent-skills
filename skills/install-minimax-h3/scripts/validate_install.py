#!/usr/bin/env python3
"""Validate a MiniMax H3 ComfyUI installation and optional live API."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from urllib.error import URLError
from urllib.request import urlopen


def fetch_json(url: str) -> dict:
    with urlopen(url, timeout=5) as response:  # nosec: URL is user-supplied and normally localhost
        return json.loads(response.read().decode("utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--comfyui", required=True, help="ComfyUI root containing main.py")
    parser.add_argument("--models-dir", help="Models root; defaults to <comfyui>/models")
    parser.add_argument("--base-url", help="Optional running server URL, for example http://127.0.0.1:7777")
    parser.add_argument("--manifest", help="Override bundled model manifest")
    args = parser.parse_args()

    comfyui = Path(args.comfyui).expanduser().resolve()
    models = Path(args.models_dir).expanduser().resolve() if args.models_dir else comfyui / "models"
    manifest_path = (
        Path(args.manifest).expanduser().resolve()
        if args.manifest
        else Path(__file__).resolve().parents[1] / "references" / "model-manifest.json"
    )
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    checks: list[dict] = []

    def add(name: str, ok: bool, detail: str) -> None:
        checks.append({"name": name, "ok": bool(ok), "detail": detail})

    add("comfyui_main", (comfyui / "main.py").exists(), str(comfyui / "main.py"))
    node = comfyui / "comfy_extras" / "nodes_minimax_h3.py"
    add("native_h3_node_source", node.exists(), str(node))

    for item in manifest["files"]:
        path = models / Path(item["path"])
        if not path.exists():
            add(f"model:{item['path']}", False, "missing")
            continue
        actual = path.stat().st_size
        expected = int(item["bytes"])
        add(
            f"model:{item['path']}",
            actual == expected,
            f"actual={actual} expected={expected}",
        )

    if args.base_url:
        base = args.base_url.rstrip("/")
        try:
            stats = fetch_json(f"{base}/system_stats")
            add("api_system_stats", bool(stats), f"{base}/system_stats")
        except (URLError, TimeoutError, json.JSONDecodeError, OSError) as exc:
            add("api_system_stats", False, f"{type(exc).__name__}: {exc}")
        try:
            object_info = fetch_json(f"{base}/object_info/MiniMaxH3ReferenceToVideo")
            add("api_ref2va_node", "MiniMaxH3ReferenceToVideo" in object_info, f"{base}/object_info")
        except (URLError, TimeoutError, json.JSONDecodeError, OSError) as exc:
            add("api_ref2va_node", False, f"{type(exc).__name__}: {exc}")

    ok = all(check["ok"] for check in checks)
    report = {
        "ok": ok,
        "comfyui": str(comfyui),
        "models_dir": str(models),
        "checks": checks,
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
