---
name: install-minimax-h3
description: Probe a Windows or Linux machine and plan, install, upgrade, validate, or repair a local MiniMax H3 ComfyUI environment using a hardware-aware profile. Use when a user asks to install MiniMax H3, configure H3 for a GPU, choose model quantization or memory flags, reuse an existing ComfyUI installation, download H3 model files, or diagnose whether local H3 is feasible.
---

# Install MiniMax H3

Build a reversible local H3 installation from measured machine facts. Never assume that the configuration from one GPU is suitable for another.

## Workflow

1. Run `scripts/probe_machine.py` before downloading or changing anything.
2. Read `references/hardware-profiles.md` and select the highest conservative profile that passes its VRAM, RAM, disk, operating-system, and GPU checks.
3. Present one compact preflight summary: detected hardware, recommended profile, expected download, target paths, existing ComfyUI strategy, and known risks.
4. Ask the user to confirm only when the next action downloads models, changes an existing runtime, or selects between materially different profiles.
5. Install or repair the environment without overwriting a working ComfyUI tree.
6. Run `scripts/validate_install.py`, start a localhost-only service, verify the native H3 node, and run a short smoke render before recommending a final render.
7. Save an installation report containing versions, model files, profile, launcher flags, validation results, and rollback instructions.

## Discovery rules

- Prefer the Python runtime already bundled with ComfyUI when the system has no Python.
- Identify all NVIDIA GPUs and choose the highest-VRAM device unless the user selects another one.
- Treat AMD, Intel, Apple Silicon, WSL without CUDA passthrough, and NVIDIA GPUs below the local profile floor as cloud-first routes.
- Check free space on the actual model volume, not only the system drive.
- Check whether the target ComfyUI tree is a Git checkout, a portable build, or a managed installation.
- Check for `comfy_extras/nodes_minimax_h3.py` and query `/object_info/MiniMaxH3ReferenceToVideo` after startup.

## Installation strategy

Use an isolated sidecar core when the existing ComfyUI is old, non-Git, heavily customized, or production-critical. Read `references/windows-sidecar.md` for the validated Windows pattern. Upgrade in place only when the user explicitly chooses it and a rollback exists.

Use the exact files in `references/model-manifest.json`. Download only the model family required by the selected mode. For the Ref2VA package, perform a dry run first, show the expected size, then download with resume support. Do not use broad wildcards such as `*nvfp4*`.

Keep the first stable launch minimal:

- listen on `127.0.0.1` only;
- disable third-party custom nodes;
- reuse an existing model library when safe;
- keep input, output, temp, and user data outside the sidecar code tree;
- preserve the existing PyTorch build unless a verified H3 dependency requires a change;
- record every package mutation.

## Profile selection

Treat the profiles as conservative routing heuristics, not official minimum requirements. Require a smoke test on every new machine.

- `quality-32gb`: target high-quality 768p-class 10-second renders after a 480p Turbo smoke test.
- `balanced-24gb`: start at 480p or 576p Turbo; unlock 768p only after successful memory and runtime checks.
- `compatibility-16gb`: use short 352p–480p Turbo tests with aggressive offload and fast local NVMe.
- `experimental-12gb`: preview-only; expect heavy offload and long runtimes.
- `cloud-only`: do not attempt a large local model download unless the user overrides with a documented experimental plan.

Read the exact thresholds and launcher guidance in `references/hardware-profiles.md`.

## Validation gates

Require all applicable gates before declaring success:

1. CUDA is available and the selected GPU matches the launcher device.
2. PyTorch and CUDA versions are recorded; no unexpected downgrade occurred.
3. The selected model files exist and meet their expected byte-size checks.
4. The H3 node source exists.
5. `/system_stats` responds from the localhost service.
6. The required H3 node appears in `/object_info`.
7. A 4–5 second low-cost smoke render produces video and, when requested, native audio without OOM.
8. The service is stopped after validation unless the user asks to keep it running.

## Safety and reporting

- Never delete models, custom nodes, user data, or a working ComfyUI installation as part of repair.
- Never claim a lower-memory profile is production-ready from detection alone.
- Do not expose ComfyUI to the LAN or internet by default.
- Report model licenses and the source URLs from `references/official-sources.md`.
- When blocked, provide the exact failed gate and the smallest safe next action.

## Bundled resources

- `scripts/probe_machine.py`: emit a machine inventory and recommended profile as JSON or Markdown.
- `scripts/validate_install.py`: validate model files, H3 node availability, and optional live API endpoints.
- `references/hardware-profiles.md`: profile thresholds and render/launcher recommendations.
- `references/windows-sidecar.md`: reversible Windows sidecar deployment pattern.
- `references/model-manifest.json`: exact Ref2VA model paths and expected byte sizes.
- `references/official-sources.md`: primary sources and provenance notes.
