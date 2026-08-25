#!/usr/bin/env python3
"""Probe a machine and recommend a conservative MiniMax H3 local profile."""

from __future__ import annotations

import argparse
import ctypes
import json
import os
import platform
from pathlib import Path
import shutil
import subprocess
import sys
from typing import Any


GIB = 1024 ** 3


def run_command(command: list[str]) -> tuple[int, str]:
    try:
        completed = subprocess.run(
            command,
            check=False,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=15,
        )
        return completed.returncode, completed.stdout.strip() or completed.stderr.strip()
    except (OSError, subprocess.TimeoutExpired) as exc:
        return 127, str(exc)


def system_ram_gib() -> float | None:
    if os.name == "nt":
        class MemoryStatusEx(ctypes.Structure):
            _fields_ = [
                ("dwLength", ctypes.c_ulong),
                ("dwMemoryLoad", ctypes.c_ulong),
                ("ullTotalPhys", ctypes.c_ulonglong),
                ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong),
                ("ullAvailPageFile", ctypes.c_ulonglong),
                ("ullTotalVirtual", ctypes.c_ulonglong),
                ("ullAvailVirtual", ctypes.c_ulonglong),
                ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
            ]

        status = MemoryStatusEx()
        status.dwLength = ctypes.sizeof(status)
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
            return round(status.ullTotalPhys / GIB, 2)
        return None

    meminfo = Path("/proc/meminfo")
    if meminfo.exists():
        for line in meminfo.read_text(encoding="utf-8").splitlines():
            if line.startswith("MemTotal:"):
                kib = int(line.split()[1])
                return round(kib * 1024 / GIB, 2)
    return None


def nvidia_gpus() -> list[dict[str, Any]]:
    executable = shutil.which("nvidia-smi")
    if not executable:
        return []

    fields = "index,name,memory.total,driver_version,compute_cap"
    code, output = run_command(
        [executable, f"--query-gpu={fields}", "--format=csv,noheader,nounits"]
    )
    include_compute = code == 0
    if not include_compute:
        fields = "index,name,memory.total,driver_version"
        code, output = run_command(
            [executable, f"--query-gpu={fields}", "--format=csv,noheader,nounits"]
        )
    if code != 0:
        return []

    result: list[dict[str, Any]] = []
    for line in output.splitlines():
        parts = [part.strip() for part in line.split(",")]
        if len(parts) < 4:
            continue
        item: dict[str, Any] = {
            "index": int(parts[0]),
            "name": parts[1],
            "vram_mib": int(float(parts[2])),
            "driver": parts[3],
        }
        if include_compute and len(parts) >= 5:
            item["compute_capability"] = parts[4]
        result.append(item)
    return result


def torch_info() -> dict[str, Any]:
    try:
        import torch  # type: ignore

        return {
            "installed": True,
            "version": torch.__version__,
            "cuda_runtime": torch.version.cuda,
            "cuda_available": bool(torch.cuda.is_available()),
            "device_count": int(torch.cuda.device_count()),
        }
    except Exception as exc:  # import failures are evidence, not fatal to probing
        return {"installed": False, "error": f"{type(exc).__name__}: {exc}"}


def resolve_comfyui(value: str | None) -> Path | None:
    candidates: list[Path] = []
    if value:
        candidates.append(Path(value))
    for env_name in ("COMFYUI_ROOT", "COMFYUI_PATH"):
        if os.environ.get(env_name):
            candidates.append(Path(os.environ[env_name]))
    cwd = Path.cwd()
    candidates.extend([cwd, cwd / "ComfyUI", cwd / "repos" / "ComfyUI-H3"])

    for candidate in candidates:
        resolved = candidate.expanduser().resolve()
        if (resolved / "main.py").exists() and (resolved / "comfy").exists():
            return resolved
        nested = resolved / "ComfyUI"
        if (nested / "main.py").exists() and (nested / "comfy").exists():
            return nested
    return None


def free_disk_gib(target: Path) -> float | None:
    probe = target
    while not probe.exists() and probe != probe.parent:
        probe = probe.parent
    try:
        return round(shutil.disk_usage(probe).free / GIB, 2)
    except OSError:
        return None


def choose_profile(vram_mib: int, ram_gib: float | None, disk_gib: float | None) -> str:
    ram = ram_gib or 0
    disk = disk_gib or 0
    if disk < 55:
        return "blocked-storage"
    if vram_mib >= 30000 and ram >= 48:
        return "quality-32gb"
    if vram_mib >= 23000 and ram >= 32:
        return "balanced-24gb"
    if vram_mib >= 15500 and ram >= 32:
        return "compatibility-16gb"
    if vram_mib >= 11500 and ram >= 48:
        return "experimental-12gb"
    return "cloud-only"


def profile_settings(profile: str) -> dict[str, Any]:
    profiles: dict[str, dict[str, Any]] = {
        "quality-32gb": {
            "smoke": {"resolution": "864x480", "duration_seconds": 5, "steps": 4, "turbo": True},
            "final": {"resolution": "1344x768", "duration_seconds": 10, "steps": 20, "turbo": False},
            "launcher_flags": ["--reserve-vram", "1", "--async-offload", "2", "--cache-none"],
        },
        "balanced-24gb": {
            "smoke": {"resolution": "864x480", "duration_seconds": 5, "steps": 4, "turbo": True},
            "final": {"resolution": "1024x576", "duration_seconds": 10, "steps": 4, "turbo": True},
            "launcher_flags": ["--reserve-vram", "1.5", "--async-offload", "2", "--cache-none"],
        },
        "compatibility-16gb": {
            "smoke": {"resolution": "608x352", "duration_seconds": 5, "steps": 4, "turbo": True},
            "final": {"resolution": "864x480", "duration_seconds": 5, "steps": 4, "turbo": True},
            "launcher_flags": ["--lowvram", "--reserve-vram", "1", "--cache-none"],
        },
        "experimental-12gb": {
            "smoke": {"resolution": "608x352", "duration_seconds": 4, "steps": 4, "turbo": True},
            "final": None,
            "launcher_flags": ["--lowvram", "--reserve-vram", "0.8", "--cache-none"],
        },
        "blocked-storage": {"smoke": None, "final": None, "launcher_flags": []},
        "cloud-only": {"smoke": None, "final": None, "launcher_flags": []},
    }
    return profiles[profile]


def build_report(args: argparse.Namespace) -> dict[str, Any]:
    comfyui = resolve_comfyui(args.comfyui)
    if args.models_dir:
        models_dir = Path(args.models_dir).expanduser().resolve()
    elif comfyui:
        models_dir = comfyui / "models"
    else:
        models_dir = Path.cwd()

    gpus = nvidia_gpus()
    selected = max(gpus, key=lambda gpu: gpu["vram_mib"]) if gpus else None
    ram = system_ram_gib()
    disk = free_disk_gib(models_dir)
    profile = choose_profile(selected["vram_mib"], ram, disk) if selected else "cloud-only"

    h3_node = None
    comfy_version = None
    if comfyui:
        h3_node = (comfyui / "comfy_extras" / "nodes_minimax_h3.py").exists()
        version_file = comfyui / "comfyui_version.py"
        if version_file.exists():
            text = version_file.read_text(encoding="utf-8", errors="replace")
            for line in text.splitlines():
                if "__version__" in line and "=" in line:
                    comfy_version = line.split("=", 1)[1].strip().strip("'\"")
                    break

    return {
        "schema_version": "1.0",
        "platform": {
            "system": platform.system(),
            "release": platform.release(),
            "machine": platform.machine(),
            "python": sys.version.split()[0],
            "python_executable": sys.executable,
        },
        "system_ram_gib": ram,
        "nvidia_gpus": gpus,
        "selected_gpu": selected,
        "torch": torch_info(),
        "comfyui": {
            "root": str(comfyui) if comfyui else None,
            "version": comfy_version,
            "native_h3_node": h3_node,
        },
        "models_dir": str(models_dir),
        "models_volume_free_gib": disk,
        "recommended_profile": profile,
        "recommended_settings": profile_settings(profile),
        "notes": [
            "Profile thresholds are conservative project heuristics, not official MiniMax minimum requirements.",
            "Run a short smoke render before increasing duration, resolution, or sampling steps.",
        ],
    }


def markdown(report: dict[str, Any]) -> str:
    gpu = report["selected_gpu"] or {}
    settings = report["recommended_settings"]
    lines = [
        "# MiniMax H3 machine probe",
        "",
        f"- OS: {report['platform']['system']} {report['platform']['release']}",
        f"- Python: {report['platform']['python']} ({report['platform']['python_executable']})",
        f"- GPU: {gpu.get('name', 'No NVIDIA GPU detected')}",
        f"- VRAM: {gpu.get('vram_mib', 0)} MiB",
        f"- System RAM: {report['system_ram_gib']} GiB",
        f"- Models volume free: {report['models_volume_free_gib']} GiB",
        f"- ComfyUI: {report['comfyui']['root'] or 'not detected'}",
        f"- Native H3 node: {report['comfyui']['native_h3_node']}",
        f"- Recommended profile: **{report['recommended_profile']}**",
        "",
        "## Recommended settings",
        "",
        "```json",
        json.dumps(settings, indent=2, ensure_ascii=False),
        "```",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--comfyui", help="Existing ComfyUI root or portable parent")
    parser.add_argument("--models-dir", help="Target or existing ComfyUI models directory")
    parser.add_argument("--format", choices=("json", "markdown"), default="json")
    parser.add_argument("--output", help="Optional report output path")
    args = parser.parse_args()

    report = build_report(args)
    rendered = json.dumps(report, indent=2, ensure_ascii=False) if args.format == "json" else markdown(report)
    if args.output:
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
