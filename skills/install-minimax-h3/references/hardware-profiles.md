# Hardware profiles

These are conservative project heuristics for the ComfyUI INT8/NVFP4 Ref2VA path. MiniMax does not publish these single-GPU thresholds. Always smoke-test the exact machine.

| Profile | Routing threshold | First test | Default final ceiling | Notes |
| --- | --- | --- | --- | --- |
| `quality-32gb` | NVIDIA, at least 30,000 MiB VRAM, 48 GiB RAM, 55 GiB free | 864×480, 5 s, 4-step Turbo | 1344×768, 10 s, 20 steps | Validated on RTX 5090 32GB; 10.125 s completed in 11:42 |
| `balanced-24gb` | NVIDIA, at least 23,000 MiB VRAM, 32 GiB RAM, 55 GiB free | 864×480, 5 s, 4-step Turbo | 1024×576, 10 s, 4-step Turbo | Try 768p only after a clean smoke test |
| `compatibility-16gb` | NVIDIA, at least 15,500 MiB VRAM, 32 GiB RAM, fast NVMe | 608×352, 5 s, 4-step Turbo | 864×480, 5 s, 4-step Turbo | Offload-heavy; runtime can dominate |
| `experimental-12gb` | NVIDIA, at least 11,500 MiB VRAM, 48 GiB RAM, fast NVMe | 608×352, 4 s, 4-step Turbo | No default final | Preview or research only |
| `cloud-only` | Anything below the above or unsupported accelerator | None | Use a cloud engine | Do not download 44+ GB by default |

## Common flags

Start from `--cache-none`. Add `--lowvram` only for compatibility profiles. Keep the service localhost-only. `--use-sage-attention` is optional and must be import-tested before launch.

The exact launcher syntax changes with ComfyUI releases. Query `main.py --help` rather than assuming a flag exists.

## Promotion rule

Promote only one dimension at a time:

1. duration;
2. resolution;
3. non-Turbo sampling steps;
4. extra references;
5. third-party custom nodes.

If a render fails, return to the last passing combination and record peak VRAM, system RAM, runtime, and error text.
