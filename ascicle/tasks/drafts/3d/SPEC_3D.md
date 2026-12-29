# Spec: Depth and a camera for Ascicle (3D)

Status: waiting for your decision. Nothing is built. A judge has read it, and the findings are worked in. Plan: `tasks/plan_3d.md`

## Objective

A scene gets real depth. Things stand nearer or farther away, a camera moves between them, and solid things show their sides. A flight through a city at night, or a slow circle around a lighthouse, takes no maths.

It stays one framework. Whoever makes a flat scene notices nothing, and all seven scenes stay the same, letter for letter.

## How it feels to use

```python
from ascicle import Backdrop, Box, Scene, Stars


def main():
    scene = Scene()
    scene.add(Backdrop(top="black", bottom="midnight blue"), Stars())
    scene.add(Box(y=100, z=2400, width=5000, height=1, depth=5000, colour="dark grey"))
    for z in range(0, 800, 40):
        scene.add(make_tower(x=-50, z=z))
        scene.add(make_tower(x=50, z=z))
    scene.camera.every_frame(fly_forward)
    scene.play()


def make_tower(x, z):
    tower = Box(x=x, y=40, z=z, width=24, height=120, depth=24, colour="purple")
    tower.every_frame(come_back_far_away)
    return tower


def fly_forward(camera, scene):
    camera.z += 10 * scene.seconds


def come_back_far_away(tower, scene):
    is_behind_us = tower.z < scene.camera.z
    if is_behind_us:
        tower.z += 800


main()
```

## Three ideas to learn

### 1. `z`: how far away

- Every thing and group gets `z`. `z=0` is where everything is today. Larger is farther away.
- The camera stands 100 in front of that. So at `z=100` a thing looks half as big, and at `z=300` a quarter.
- Nearer things hide farther ones by themselves. `layer` only decides between things at the same distance, as it does today.
- `z="sky"` pins a thing behind everything, such as a moon. It keeps its place and size however the camera moves. `Backdrop` and `Stars` are always there.
- `x` and `y` keep their meaning. Far away, the ground at `y=100` rises towards the horizon at `y=50`.
- A group's `scale` also scales the `z` and `depth` of its parts.
- `scene.left`, `right`, `top` and `bottom` are the edges at `z=0`. `wrap_around` goes by the screen, so it works at any distance.

### 2. `scene.camera`

- It has `x`, `y`, `z` and `every_frame`, like any thing. It starts at `x=0, y=50, z=-100`, which shows exactly today's picture.
- `camera.turn` looks to the right and `camera.tilt` looks up, in degrees. Negative numbers look left and down.
- `camera.look_at(house)` sets both once. Call it in every frame to keep looking.
- `orbit(..., depth=100)` really moves nearer and farther away, for planets and for the camera. Without `depth` it works as today.

### 3. Solid things

- `Box(depth=20)` is a real block. Without `depth` it is flat, as today.
- `Polygon(points, depth=20)` gives any outline a thickness. A triangle becomes a pitched roof.
- `Cylinder(width, height, top_width=...)` is new: a pillar, or a cone with `top_width=0`. Also tree trunks and lamps.
- `Ball` needs nothing. It is round from every side.
- `turn` turns a group or a solid thing around its upright middle, in degrees: `house.turn += 20 * scene.seconds`. Seen from above, it goes clockwise. `flipped` mirrors first, then `turn` turns.

What faces you and what turns:

| Thing | In a turned group |
|---|---|
| `Box`, `Polygon`, `Cylinder` | Turn with it, so a window stays on its wall |
| `Sprite`, `Text`, `Ball`, `Ring`, `Particles`, `Drawn` | Change place, but always face you, like a cardboard figure |

A part made of flat things, such as the cruiser, is meant to be seen from the front. From the side it falls apart.

Light belongs to the world, not to the camera, so a wall keeps its letters while you fly past. Each side of a solid is evenly lit, and differs from its neighbours. `flat` changes nothing there. With `lit_by`, a sun behind a planet leaves its front dark. Distance changes where light comes from, not how strong it is.

`glow` and particles have a distance too: a nearer wall hides them. `Text` stays one character big at any distance.

The mouse goes by what you see: `is_over`, `on_click`, `is_near` and `way_to` compare places on the screen.

## Why this style

| Library | What we take | What we leave |
|---|---|---|
| Ursina | `z` beside `x` and `y`, a camera you move like a thing, `look_at` | Three rotations for everything, models, textures |
| p5.js | `box(width, height, depth)`: a third size makes it solid | A camera with nine numbers |
| Manim | A camera that can keep moving by itself | Angles called phi, theta and gamma |
| donut.c | One remembered depth for each letter | Its maths in the scene |

## What we measured

Trials with throwaway code, at 363x100 on this Mac. The limit is 67 ms. Pictures and code are in `tasks/drafts/3d`.

| Trial | Time per frame |
|---|---|
| Flight between 40 towers, with today's `Polygon` | 46 ms |
| Turning block, cylinder and cone | 12 ms |
| 740 walls and windows, things sorted from far to near | 15 ms, but windows go missing |
| The same with a depth for every letter | 17 ms, all correct |
| Today's scenes, if everything is drawn again in each frame | 84 to 389 ms |

What this means:

- **Pure Python is fast enough**, if flat sides are filled a line at a time and each letter remembers its depth.
- **Moving the camera is the expensive part.** Today only what changes is drawn. When the camera moves, everything changes.
- **`grain` is the slowest:** about 274 of the mountains' 389 ms. `glow` and big `Drawn` shapes come next. `Backdrop` takes 48 to 65 ms, but it stays still and is remembered.
- **Close walls look empty.** Scenes should stay wide and distant, with small subjects, as in 2D.
- **The trial block showed its wrong sides**, because its corners were typed in the wrong order. The framework must find out by itself which sides face you.

## Decisions

1. **One framework, not a second one.** Everything has a `z` that is normally 0. A separate `Scene3D` would split the guide and the parts in `models/`.
2. **A scene without depth takes today's path through the code.** That keeps the seven scenes the same and just as fast.
3. **A depth for every letter, not sorting.** Sorting is 2 ms faster and loses windows. At the same depth, today's order counts, so a window exactly on its wall is in front.
4. **Only `turn`, no other rotations.** Most things stand upright. More comes when a scene needs it.
5. **No model files.** Blocks, cylinders, balls and sprites fit the calm look, and letters are too coarse for more.

## Boundaries

`SPEC.md` applies in full: its rules, code style and judge. Also:

- **Always**: compare all seven scenes with the last commit, letter for letter, at 80x24, 156x43 and 284x100.
- **Ask first**: anything that changes how an existing scene looks or is written.
- **Never**: matrices, vectors or sine in a scene or in the guide's examples for beginners.

## Success criteria

1. All seven scenes are the same, letter for letter, and at most 2 ms slower. They are also the same when sent through the new 3D path, so one `z` never changes the rest of a picture.
2. Two new 3D scenes, built with only the guide, take 67 ms or less at 363x100 while the camera moves.
3. Neither scene contains sine, cosine or its own perspective maths.
4. Windows on all four walls, tested from 36 directions: those facing you are never hidden, the others never show through.
5. A block, a cylinder and a cone are recognised at 156x43 by a judge who was not told what they are.
6. Existing parts such as the cruiser and the moon work in a 3D scene without changes, seen from the front.
7. In a flight of 60 seconds, nothing flickers or pops in. You judge this by eye.
8. Every framework file stays under 200 lines.

## Left out for now

Shadows that fall on other things, model files, textures, walking with the keyboard, things bumping into each other, and rolling or tilting single things.

## Questions for the trials, not for you

- Do letters flicker while the camera moves slowly? A still picture cannot show it.
- Should far things fade into the night by themselves? Other engines call this fog. Tried in the first 3D scene.
- Should `Stars` move when the camera turns?
- Water that ripples and lies flat to the horizon: `Drawn` always faces you. Is `Drawn` with `z="sky"` good enough?
