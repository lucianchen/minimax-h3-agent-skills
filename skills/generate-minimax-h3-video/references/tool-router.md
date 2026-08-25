# Tool router

Ask for an engine choice only when the user has not selected one and more than one route meets the brief.

| Need | Local MiniMax H3 | Grok Imagine | 即梦 / Seedream |
| --- | --- | --- | --- |
| Private local references | Best | Requires upload | Requires upload |
| Multiple reference types | Best with Ref2VA | Prefer one strong image | Prefer one strong image or supported subject reference |
| Native stereo audio | Supported | UI-dependent | UI/mode-dependent |
| Fast first attempt | Slow local inference | Usually strong | Usually strong |
| Reproducible seed/workflow | Strong | Limited | Limited |
| Chinese prompt/UI | Usable, English H3 format preferred | English usually simplest | Strong |
| Marginal cost after setup | Electricity + hardware time | Subscription/credits/rate limit | Membership/credits |
| Hardware requirement | High | Browser only | Browser only |

Use this user-facing choice when all routes remain viable:

1. **Local H3** — private and reproducible; slower; uses local GPU.
2. **Grok Imagine** — fast cloud action/camera exploration; uploads the reference.
3. **即梦** — Chinese creator workflow; uploads the reference and consumes membership/credits.
4. **Compare all three** — same reference, timing, and delivery spec; highest total cost but best evidence.

If the machine probe returns `cloud-only`, do not present local H3 as the recommended option. If the user already requested a specific engine, honor it and present alternatives only as fallback paths.
