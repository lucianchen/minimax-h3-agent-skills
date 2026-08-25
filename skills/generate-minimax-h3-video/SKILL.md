---
name: generate-minimax-h3-video
description: Plan, route, generate, compare, and verify MiniMax H3 video packages with local ComfyUI, Grok Imagine, or 即梦/Seedream. Use when a user asks to make an H3 video, choose an AI video engine, adapt one storyboard across tools, select a quality/cost profile, submit a render, compare outputs, or prepare a reproducible video handoff package.
---

# Generate MiniMax H3 Video

Turn a confirmed creative direction into a reproducible video package while giving the user meaningful choices only at decision points that affect quality, privacy, cost, or turnaround time.

## Dependencies

For local H3 prompt writing, require the official `h3-prompt-writing` skill and its `references/base-en.txt` and `references/ref-en.txt`. If it is missing, install it from <https://github.com/MiniMax-AI/MiniMax-H3> before writing an H3 prompt. Use `h3-comic-pv` when the request is a character PV or motion package and that skill is available.

## Workflow

1. Build a compact brief from information already supplied: goal, subject, duration, aspect ratio, platform, references, audio, privacy, budget, and deadline.
2. Select the H3 input mode from the available references.
3. Present a simple time-block storyboard and stop for confirmation when the request is a PV, advertisement, or other high-composition motion package.
4. Route the render engine. Ask the user only if two or more engines remain materially viable and the user has not already chosen one.
5. Adapt the same creative intent into each selected engine's native prompt dialect.
6. Show the files to be uploaded, selected quality settings, estimated cost basis, and whether the action is paid before external submission.
7. Create a render manifest with `scripts/build_render_manifest.py` before submitting.
8. Generate, download or collect the result, validate media metadata, and inspect representative frames.
9. Ask the user to choose `keep`, `revise`, or `regenerate`.
10. Deliver the video, prompt, references, settings, seed/job ID when available, measured runtime, cost record, QA notes, and editing instructions.

## H3 input routing

- `T2VA`: text only.
- `I2VA`: one first frame that must animate forward.
- `FL2VA`: first and last frames define the path.
- `L2VA`: only the last frame is fixed.
- `Ref2VA`: multiple identity, style, motion, video, or audio references.

Use the exact section order from `h3-prompt-writing`. H3 Ref2VA prompts use `subject_definitions`, `summary`, `retention_analysis`, `detailed_description`, `overall_soundscape`, and `non_diegetic_music` in English.

## Engine choice

Read `references/tool-router.md` before presenting choices.

- Choose `local-h3` for privacy, reproducibility, native stereo audio, multiple references, or repeated iteration on a capable NVIDIA machine.
- Choose `grok-imagine` for fast cloud exploration, simple single-reference image-to-video, and strong camera/action experiments when the user accepts upload and plan limits.
- Choose `jimeng` for Chinese prompt control, creator-friendly UI iteration, and Seedream/即梦 membership workflows.
- Choose `compare-all` when the user wants evidence rather than an early winner. Hold reference image, duration, aspect ratio, output normalization, and creative beats constant.

Do not imply that an engine is free because it has no visible per-render price. Record subscription allocation, credits, electricity, hardware amortization, and failed attempts separately.

## Quality profiles

For a standard comparison, use 10 seconds, 16:9, 24 fps, and normalize delivery to 1280×720:

- local H3: render the nearest supported 768p-class shape, then scale once to 1280×720; keep the raw master.
- Grok: select 720p, 10 s, 16:9, audio on when supported.
- 即梦: select 720p or the closest high-quality 16:9 10-second option, then normalize once.

For local H3, use the profile emitted by `install-minimax-h3/scripts/probe_machine.py`. Start with a 4–5 second Turbo smoke test. Increase only one of duration, resolution, steps, reference count, or custom-node complexity at a time.

## Prompt adaptation

Read `references/engine-context.md` before generating multi-engine prompts.

- Keep creative intent, subject identity, action order, camera direction, duration, and negative constraints equivalent.
- Do not force literal H3 field syntax into a cloud UI when its model responds better to a compact native prompt.
- For Grok single-reference video, collapse all picture labels into `the uploaded reference image`.
- For 即梦, write Chinese, keep the main prompt within the current character limit, compress the timeline into a few causal action blocks, and separate negative constraints when the UI supports them.
- Prefer a clean title-safe ending and add exact text in post unless the test specifically measures text rendering.

## Submission and consent

Before an external render, state:

1. destination service;
2. exact reference files to upload;
3. duration, aspect ratio, resolution, and audio setting;
4. visible credits or subscription basis;
5. whether clicking submit creates a paid or rate-limited job.

If the user already authorized that specific upload and render, proceed without asking again. Never change a plan, purchase credits, or publish a result without explicit authorization.

## Verification

Run `scripts/verify_video.py` on every collected output. Then inspect frames at the beginning, each major action transition, the highest-motion beat, and the final hold. Read `references/quality-gates.md` for the review rubric.

Compare engines on:

- identity and body-proportion retention;
- prop and costume stability;
- motion decisiveness and camera choreography;
- motion blur versus subject clarity;
- temporal continuity and anatomy;
- native audio usefulness;
- instruction following and text rendering;
- latency, retries, marginal cost, and reproducibility.

## Deliverables

Package these files together:

- normalized 720p comparison videos and untouched masters;
- reference images and prompt files;
- render manifests and media-inspection JSON;
- UI screenshots showing settings and job/result state;
- a cost ledger with assumptions;
- a shot-by-shot QA table;
- editing notes and disclosure text for the target platform.

## Bundled resources

- `scripts/build_render_manifest.py`: create a reproducible render request record.
- `scripts/verify_video.py`: inspect video/audio metadata and validate expected delivery specs.
- `references/tool-router.md`: engine decision matrix and choice wording.
- `references/engine-context.md`: prompt and reference packaging per engine.
- `references/quality-gates.md`: frame QA and comparison rubric.
- `references/cost-ledger.md`: measured and allocated cost method.
- `assets/workflows/`: official ComfyUI H3 workflow templates bundled for convenience.
