# Video quality gates

## Media gate

- expected duration within 0.25 seconds;
- expected aspect ratio and normalized delivery resolution;
- stable frame rate;
- decodable H.264 or agreed editing codec;
- audio stream present when requested.

## Visual gate

Inspect at least the first frame, every major action transition, the maximum-motion moment, and the final frame.

Score each category from 1 to 5:

1. identity retention;
2. full-body proportion and anatomy;
3. costume and prop stability;
4. action clarity and physical causality;
5. camera/action counterpoint;
6. subject sharpness versus intentional background blur;
7. environment continuity;
8. final hold and title-safe composition;
9. audio usefulness;
10. prompt compliance.

Record visible defects with timestamps. Distinguish acceptable directional motion blur from full-frame softness, ghost limbs, duplicated props, morphing, or temporal smearing.

## Decision

- `keep`: no blocking defect; proceed to normalization and editing.
- `revise`: creative structure works; change only the failed prompt sections or settings.
- `regenerate`: identity, anatomy, prop, duration, or core motion is unusable.
