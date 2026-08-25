# Reversible Windows sidecar pattern

Use this pattern when an existing portable ComfyUI is old, non-Git, or full of custom nodes.

1. Record the existing ComfyUI, Python, PyTorch, CUDA, GPU, custom-node list, model path, and launcher.
2. Back up code and user configuration. Exclude models, input, output, temp, and caches from code archives.
3. Clone or unpack a compatible official ComfyUI core into a separate `repos/ComfyUI-H3` directory.
4. Reuse the existing embedded Python and shared model directory only after checking package compatibility.
5. Keep sidecar input, output, temp, and user directories inside the new workspace.
6. Launch the sidecar by inserting its root at the front of `sys.path` and executing its `main.py`.
7. Bind to `127.0.0.1` on a non-conflicting port and disable all custom nodes for the first launch.
8. Verify `/system_stats` and the required H3 object-info endpoint.
9. Run a short Turbo smoke render, stop the service, and write a validation report.

Do not overwrite the original portable launcher or move the original models. Rollback is stopping the sidecar and using the original launcher; package changes in a shared Python runtime still require their own package lock or backup.

Validated practice example: ComfyUI 0.33.0 sidecar, Python 3.13.11 embedded, PyTorch 2.12.0+cu130, CUDA 13.0, RTX 5090 32GB, localhost port 7777.
