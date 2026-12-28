# Implementation Plan: Ascicle — V1

Source spec: `SPEC.md`
Full tasks with checks: `tasks/todo.md`

## Overview

Build the framework in small steps, each ending with something you can see on screen. The coffee cup comes first because we already know exactly how it should look. The solar system and city then add what they need. The aquarium and mountain train then show whether it works for scenes it was not designed around. Every task improves the framework, and `LOG.md` records how.

## How the pieces depend on each other

```
light, colours
      │
   shapes ──→ picture ──→ scene ──→ terminal
      │                     │
   things, Group ───────────┤
      │                     │
   particles ───────────────┤
                            │
   mouse ───────────────────┘
                            │
     coffee → solar_system → city → aquarium, mountain_train
```

## Design Decisions

1. **Every shape answers one question: "how bright are you at this point?"** Zero means "I am not here". Drawing, layers and the mouse can all rely on that one answer, and `Drawn` lets the user supply it.
2. **Each character is measured at three heights, then averaged.** This is how the current cup gets smooth edges. Layers are combined before averaging, so the new cup can match the original exactly.
3. **Steam and glow show only where they are brighter than what is behind them.** This is the coffee program's rule, applied to every scene.
4. **Things that have not changed are not drawn again.** A city is mostly still buildings. Task 5 measures whether this is enough.
5. **Particles start already flowing.** A scene opens with full steam or snow, as the coffee program does now.
6. **Particles keep the speed they are given.** Only the push from the mouse fades, like wind.
7. **`--frame` runs without a mouse** and moves time by exactly 1/15 of a second per frame.
8. **`light_from_upper_left` can be imported too.** The cup needs it inside `Drawn` to be shaded like every other shape.

## Task List

### Phase 1: Something on screen
- [ ] Task 1: Print one shaded ball
- [ ] Task 2: Play it in colour
- [ ] Task 3: Move things in front of and behind each other
- [ ] Task 4: Move several shapes as one group
- [ ] Task 5: Prove a busy scene is fast enough

### Checkpoint A: the foundation works and is fast

### Phase 2: Coffee
- [ ] Task 6: Draw the coffee cup
- [ ] Task 7: Add steam
- [ ] Task 8: Push steam with the mouse

### Checkpoint B: the new coffee looks like the old one

### Phase 3: Solar system and city
- [ ] Task 9: React to hovering and clicking
- [ ] Task 10: Add glow and rough surfaces
- [ ] Task 11: Build the solar system
- [ ] Task 12: Add polygons
- [ ] Task 13: Build the city
- [ ] Task 14: Explain mistakes in plain words

### Checkpoint C: a second judge checks the framework

### Phase 4: Prove it is general
- [ ] Task 15: Build the aquarium
- [ ] Task 16: Build the mountain train
- [ ] Task 17: Write the guide and check every success criterion

### Checkpoint D: V1 is done

## Risks

| Risk | Impact | What we do |
|---|---|---|
| A full city is too slow in plain Python | High | Measure a stand-in city in Task 5, before anything depends on the design. If it fails, stop and discuss it. |
| The new cup does not match the original | Medium | Task 6 compares them character by character. |
| The aquarium or train needs something missing | Medium | Add it and log it. Many changes mean the framework is not general yet. |
| Scenes work but do not look good | Medium | You look at every checkpoint. Tests cannot judge this. |
| Making it fast makes it hard to read | Medium | Keep fast code inside one clearly named function, and only if measurements show it is needed. |

## Order of Work

Tasks run one after another, because most build on the one before. Only Tasks 15 and 16 could be done at the same time.

## Answered Questions

1. Groups get a `flipped` setting, so fish, cars and trains can turn around. It is part of Task 4.
2. The framework has its own folder and its own git repository, with one commit after each finished task.
