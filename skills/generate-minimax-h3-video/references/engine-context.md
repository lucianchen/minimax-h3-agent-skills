# Engine context packaging

## Shared source of truth

Create one engine-neutral brief containing:

- subject identity and anatomy;
- costume and prop invariants;
- environment and lighting;
- ordered action beats;
- camera response to each action;
- duration and final hold;
- sound intent;
- negative constraints.

Adapt syntax, not creative intent.

## Local H3

- Choose T2VA/I2VA/FL2VA/L2VA/Ref2VA from actual inputs.
- Use the official H3 section names and English descriptions.
- Assign every reference a stable label and one explicit responsibility.
- Include exact timing, native soundscape, and non-diegetic music.
- Record workflow JSON, seed, steps, Turbo state, model files, resolution selector, and ComfyUI Prompt ID.

## Grok Imagine

- Prefer one strong reference image for a clean image-to-video comparison.
- Replace H3 picture labels with `the uploaded reference image`.
- Keep the timeline and camera/action logic, but remove retention-analysis boilerplate if the UI character limit requires it.
- Select duration, aspect ratio, resolution, and audio in the UI and capture a screenshot before submission.
- Record the result URL or post ID and the plan/rate-limit basis.

## 即梦 / Seedream

- Write Chinese and keep within the visible character limit.
- Compress many micro-shots into 4–6 causal time blocks.
- Describe physical action order: feet and hips start, camera responds, hair/cloth/prop follow.
- Keep negative constraints in the dedicated field when available.
- Prefer a text-safe final hold and add exact typography in post.
- Capture the model/mode, duration, aspect ratio, quality, and visible credit cost.

## Fair comparison

- Use the same hero reference image.
- Use the same 10-second action order and final hold.
- Normalize to 1280×720, 24 fps, H.264/AAC for editing.
- Keep raw masters.
- Do not count prompt-drafting time as render latency.
- Report retries and unusable generations instead of hiding them.
