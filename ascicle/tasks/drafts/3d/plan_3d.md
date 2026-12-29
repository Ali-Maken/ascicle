# Plan: Depth and a camera

Spec: `SPEC_3D.md`. Nothing starts before you say so. After each step you can stop, and what is there works.

Every step: a test that fails first, all tests, the seven scenes compared letter for letter, the speed of every scene, and the guide and `LOG.md` up to date.

## Before starting

- [ ] You watch the train and autumn, and make a small scene with only the guide (`todo.md`, 1 and 2). 3D adds pages to the guide, so gaps are easier to find now.
- [ ] You decide about merging into `main`. 3D then gets its own branch.
- [x] The tool that compares all scenes with the last commit: `python -m tests.compare_scenes`

## Step 1: Distance

Flat things stand at different distances and the camera slides between them, like cardboard figures.

- [ ] `z` for every thing and group, and `scene.camera` with `x`, `y` and `z`
- [ ] Nearer things in front, then `layer`, then the last one added. Things behind the camera are gone
- [ ] `z="sky"` for the moon, and `wrap_around` by the screen
- [ ] The seven scenes stay the same on both paths, today's and the new one
- [ ] `grain` and `glow` stay fast enough while the camera moves. If not, the guide says what to avoid
- [ ] The mouse finds things at any distance
- **Check:** the cruiser, moon and towers at different distances, unchanged, under 67 ms. You look at it moving, above all for flicker.

## Step 2: Solid things

- [ ] A depth for every letter
- [ ] `Box(depth=...)` and `Polygon(depth=...)`, with their own light on every side
- [ ] Walls that reach past the camera are cut off cleanly
- [ ] `turn` for groups and solids, and flat windows that stay on their wall
- [ ] `Cylinder` with `top_width`
- [ ] `lit_by` counts distance
- **Check:** a tower with windows on all sides, seen from 36 directions. The block, cylinder and cone at 156x43.

## Step 3: Looking around

- [ ] `camera.turn`, `camera.tilt` and `camera.look_at`
- [ ] `orbit(..., depth=...)`, also for the camera
- **Check:** a slow circle around a house, under 67 ms, without anything popping in or out.

- [ ] The guide gets a chapter: a tower with four walls, a house with a roof, a road to the horizon

## Step 4: Two scenes

Built with only the guide, as before. They are very different, so they show whether the tools are general.

- [ ] **Night flight:** slowly through a wide city, with lit windows and a glowing moon. The mouse steers a little
- [ ] **Lighthouse:** the camera circles an island at dusk. Water, rocks, one turning lamp

You may swap them for others.

## Step 5: Final check

- [ ] A fresh judge tries to break it, and every success criterion is checked
- [ ] You make a small 3D scene of your own

## Risks

| Risk | Impact | What we do |
|---|---|---|
| Letters flicker while the camera moves | High: it would spoil the calm look | You look at it after step 1, before solids are built |
| `grain`, `glow` and `Drawn` are too slow with a moving camera | High | Measured in step 1. The first idea is to remember the rough pattern instead of working it out again |
| Seven scenes change by accident | High | The letter for letter comparison after every step |
| The guide becomes too long | Medium | 3D gets one chapter at the end |
| More settings make flat scenes harder | Medium | Everything is 0 unless you set it, and the judge checks it |
