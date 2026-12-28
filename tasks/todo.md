# Tasks: Ascicle V1

Plan: `tasks/plan.md` · Spec: `SPEC.md` · What we learned: `LOG.md`

Every task also requires: `LOG.md` and `README.md` are up to date, all tests pass, and the code follows the code style file.

## Done

- [x] 1 to 5: a first picture, colour, layers, groups, speed
- [x] 6 to 8: the coffee cup, steam, pushing steam with the mouse
- [x] 8b: fixes from the first judge, `Text`, `Canvas`, the guide
- [x] 8c: installing, and tidy folders

## Phase 3: Finish the parts

### [ ] Task 9: React to hovering and clicking

- [ ] A click reaches only the front thing. Clicking any part of a group clicks the group.
- [ ] `is_over` and `is_near` are false until the mouse moves.
- [ ] A mouse signal that arrives in two halves is not lost.

### [ ] Task 10: Add glow and rough surfaces

- [ ] Glow fades with distance and never darkens what is behind it, while the shape stays solid.
- [ ] Grain stays fixed to the surface and does not flicker as the thing moves.

### [ ] Task 11: Add polygons

- [ ] Any outline can be drawn, including ones with dents.
- [ ] Glow, grain, flipping, groups and the mouse work on it like on other shapes.

### [ ] Task 12: Explain mistakes in plain words

- [ ] A wrong colour, a backwards range, a list instead of a range, or adding something that is not a thing gives one plain sentence.
- [ ] Mistakes in the user's own functions show up before the screen opens.

## Phase 4: Scenes

Each scene is built by an agent that has only read the guide, like a beginner. It reports where it got stuck. Then the framework is improved, and the scene is redone if needed.

Every scene: under 100 lines, only `ascicle` and the standard library, under 67 ms per frame at 200x60, reacts to the mouse. All but the solar system fill at least 80% of the screen.

- [ ] 13 Solar system: a glowing sun, shaded planets passing in front and behind, stars, clicking a planet does something visible
- [ ] 14 City: lit windows, cars with headlights that stop near the mouse
- [ ] **You look at both**
- [ ] 15 Aquarium: fish that swim away from the mouse, plants, bubbles
- [ ] 16 Mountains: layers fading into the distance, clouds, a lake
- [ ] 17 Train: crosses the countryside, smoke trails behind and the mouse pushes it
- [ ] 18 Autumn: a tree, leaves falling gently in the wind, a path towards the mountains
- [ ] **You look at all four**

## Phase 5: Final check

- [ ] 19 A fresh judge checks the whole framework, and its findings are fixed
- [ ] 20 Every success criterion in `SPEC.md` is checked and reported
- [ ] You make a small scene of your own using only the guide
