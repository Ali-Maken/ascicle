# Implementation Plan: Ascicle — V1

Source spec: `SPEC.md`
Full tasks with checks: `tasks/todo.md`

## Overview

Finish every part of the framework first, then build six scenes in pairs. Each scene is built by an agent that knows only the guide, so it shows what a beginner would struggle with. After each pair the framework is improved, and `LOG.md` records how.

Only one person changes the framework, because its parts share files. The final judge is someone who did not write it.

## Design Decisions

1. **Every shape answers one question: "how bright are you at this point?"** Zero means "I am not here". Drawing, layers and the mouse can all rely on that one answer, and `Drawn` lets the user supply it.
2. **Each character is measured at three heights, then averaged.** This is how the current cup gets smooth edges. Layers are combined before averaging, so the new cup can match the original exactly.
3. **Steam and glow show only where they are brighter than what is behind them.** This is the coffee program's rule, applied to every scene.
4. **Things that have not changed are not drawn again.** A city is mostly still buildings. Task 5 measures whether this is enough.
5. **Particles start already flowing.** A scene opens with full steam or snow, as the coffee program does now.
6. **Particles keep the speed they are given.** Only the push from the mouse fades, like wind.
7. **`--frame` runs without a mouse** and moves time by exactly 1/15 of a second per frame.
8. **`light_from_upper_left` can be imported too.** The cup needs it inside `Drawn` to be shaded like every other shape.

## Risks

| Risk | Impact | What we do |
|---|---|---|
| A full city is too slow in plain Python | High | `tests/measure_speed.py` measures every scene. |
| A scene needs something missing | Medium | Add it and log it. Many changes mean the framework is not general yet. |
| Scenes work but do not look good | Medium | You look at every checkpoint. Tests cannot judge this. |
| Making it fast makes it hard to read | Medium | Keep fast code inside one clearly named function, and only if measurements show it is needed. |
