# Tasks: Ascicle — V1

Plan: `tasks/plan.md` · Spec: `SPEC.md`

Every task also requires: `LOG.md` and `README.md` are up to date, all tests pass with `mise exec -- python -m unittest discover tests`, and the code follows the code style file.

---

## Phase 1: Something on screen

### [x] Task 1: Print one shaded ball

A scene with one `Ball` prints as plain text with `--frame 1`.

- **Done when:**
  - [x] The ball is round at 80x24, 120x40 and 200x60.
  - [x] It is brighter at the upper left than at the lower right.
- **Check:** run a small ball scene with `--frame 1`.
- **Needs:** nothing
- **Files:** `ascicle/__init__.py`, `ascicle/scene.py`, `ascicle/shapes.py`, `ascicle/light.py`, `ascicle/picture.py`, `tests/test_ball.py`

### [x] Task 2: Play it in colour

`scene.play()` shows the scene in colour until Ctrl+C.

- **Done when:**
  - [x] Named colours and a list of terminal colours both work.
  - [x] After Ctrl+C, a kill signal, or an error in the user's code, the cursor, colours and typing are normal.
- **Check:** play the ball and stop it in each of the three ways.
- **Needs:** Task 1
- **Files:** `ascicle/colours.py`, `ascicle/terminal.py`, `ascicle/scene.py`, `ascicle/picture.py`, `tests/test_terminal.py`

### [x] Task 3: Move things in front of and behind each other

Adds `Backdrop`, `Box`, layers and `every_frame`.

- **Done when:**
  - [x] Higher layers cover lower ones. On the same layer, the last added is in front.
  - [x] A function given to `every_frame` can move a thing and change its layer.
- **Check:** play a ball that circles in front of and behind a box.
- **Needs:** Task 2
- **Files:** `ascicle/things.py`, `ascicle/shapes.py`, `ascicle/scene.py`, `ascicle/picture.py`, `tests/test_layers.py`

### [x] Task 4: Move several shapes as one group

Adds `Group`, including groups inside groups, `scale` and `flipped`.

- **Done when:**
  - [x] Moving or scaling a group moves or scales everything inside it.
  - [x] A flipped group is a mirror image, but is still lit from the upper left.
- **Check:** play the car from the spec, without its smoke or mouse check.
- **Needs:** Task 3
- **Files:** `ascicle/things.py`, `ascicle/picture.py`, `tests/test_groups.py`

### [x] Task 5: Prove a busy scene is fast enough

Measures a stand-in city: a backdrop, 40 buildings with 20 windows each, and 10 moving cars.

- **Done when:**
  - [x] The average is under 45 ms per frame at 200x60, which leaves room for particles and glow.
  - [x] Things that have not changed are not drawn again.
- **Check:** `mise exec -- python -m tests.measure_speed`
- **Needs:** Task 4
- **Files:** `tests/measure_speed.py`, `ascicle/picture.py`

### Checkpoint A: the foundation works and is fast

- [ ] You have watched the street: `mise exec -- python -m examples.street`. This example goes away when the city replaces it.
- [x] The measured speed is reported to you: 9 ms per frame at 200x60, against a limit of 45 ms.

---

## Phase 2: Coffee

### [x] Task 6: Draw the coffee cup

Adds `Ring` and `Drawn`, then rebuilds the cup with them.

- **Done when:**
  - [x] The cup without steam matches the original character for character at 120x40.
  - [x] `../coffee/` is unchanged.
- **Check:** the comparison test passes.
- **Needs:** Task 5
- **Files:** `ascicle/shapes.py`, `ascicle/__init__.py`, `examples/coffee/`, `tests/test_coffee.py`

### [x] Task 7: Add steam

Adds `Particles` with every setting in the spec except `pushed_by_mouse`.

- **Done when:**
  - [x] Particles are born in their area, stay within their ranges, and disappear at the end of their lifetime.
  - [x] Particles born in a moving group stay behind when it moves.
- **Check:** play the coffee next to the original.
- **Needs:** Task 6
- **Files:** `ascicle/particles.py`, `ascicle/picture.py`, `ascicle/scene.py`, `examples/coffee/`, `tests/test_particles.py`

### [x] Task 8: Push steam with the mouse

Adds the mouse position and `pushed_by_mouse`.

- **Done when:**
  - [x] Mouse signals become the correct scene position.
  - [x] Only particles near the mouse path are pushed.
- **Check:** sweep the mouse through the steam.
- **Needs:** Task 7
- **Files:** `ascicle/mouse.py`, `ascicle/particles.py`, `ascicle/scene.py`, `examples/coffee/`, `tests/test_mouse.py`

### Checkpoint B: the new coffee looks like the old one

- [ ] You have compared both side by side, including the mouse.
- [ ] You have read `examples/coffee/` and find it easy to follow.

---

### [x] Task 8b: Fix what the first judge found

- **Done when:**
  - [x] Every confirmed bug has a test that failed before the fix.
  - [x] Exact characters, text and hand drawing are possible with public names.
  - [x] `README.md` lets a beginner start without opening the framework.

---

## Phase 3: Solar system and city

### [ ] Task 9: React to hovering and clicking

Adds `is_over`, `is_near`, `is_down` and `on_click`.

- **Done when:**
  - [ ] A click reaches only the front thing under the mouse. Clicking any part of a group counts as clicking the group.
  - [ ] `is_over` and `is_near` are false until the mouse moves.
  - [ ] A mouse signal that arrives in two halves is not lost.
- **Check:** play a ball that changes colour when clicked.
- **Needs:** Task 8
- **Files:** `ascicle/mouse.py`, `ascicle/things.py`, `ascicle/scene.py`, `tests/test_mouse.py`

### [ ] Task 10: Add glow and rough surfaces

Adds `glow` and `grain` to every shape.

- **Done when:**
  - [ ] Glow fades with distance and never darkens what is behind it, while the shape itself stays solid.
  - [ ] Grain stays fixed to the surface and does not flicker as the thing moves.
- **Check:** play a glowing ball beside a rough one.
- **Needs:** Task 5
- **Files:** `ascicle/light.py`, `ascicle/shapes.py`, `ascicle/picture.py`, `tests/test_light.py`

### [ ] Task 11: Build the solar system

- **Done when:**
  - [ ] Planets pass in front of and behind a glowing sun, with stars behind.
  - [ ] Clicking a planet does something visible.
  - [ ] It is under 100 lines and under 67 ms per frame at 200x60.
- **Check:** play it and click the planets.
- **Needs:** Tasks 9 and 10
- **Files:** `examples/solar_system/`, `tests/test_examples.py`, `tests/measure_speed.py`

### [ ] Task 12: Add polygons

- **Done when:**
  - [ ] Any outline can be drawn, including ones with dents.
  - [ ] Glow, grain, groups and the mouse work on it like on other shapes.
- **Check:** print a rough mountain with `--frame 1`.
- **Needs:** Task 10
- **Files:** `ascicle/shapes.py`, `ascicle/__init__.py`, `tests/test_polygon.py`

### [ ] Task 13: Build the city

- **Done when:**
  - [ ] It has lit windows, and cars with headlights that stop near the mouse.
  - [ ] At least 80% of the screen is filled.
  - [ ] It is under 100 lines and under 67 ms per frame at 200x60.
- **Check:** play it and hold the mouse near a car.
- **Needs:** Tasks 9 and 12
- **Files:** `examples/city/`, `tests/test_examples.py`, `tests/measure_speed.py`

### [ ] Task 14: Explain mistakes in plain words

- **Done when:**
  - [ ] A wrong colour, a negative size, a backwards range such as `(5, 3)`, or adding something that is not a thing gives one plain sentence.
  - [ ] The mistake is reported before the screen opens, where it can be known by then.
- **Check:** make each mistake on purpose.
- **Needs:** Task 12
- **Files:** `ascicle/colours.py`, `ascicle/things.py`, `ascicle/shapes.py`, `ascicle/particles.py`, `tests/test_mistakes.py`

### Checkpoint C: a second judge checks the framework

- [ ] You are happy with how all three examples look and react.
- [ ] Every file in `ascicle/` is under 200 lines.
- [ ] A fresh judge finds no serious problems.

---

## Phase 4: Prove it is general

### [ ] Task 15: Build the aquarium

- **Done when:**
  - [ ] Fish, plants and bubbles move, and fish swim away from the mouse.
  - [ ] It meets the same length, fill and speed limits as the city.
  - [ ] Every change it needed in `ascicle/` is in `LOG.md`.
- **Check:** play it and chase the fish.
- **Needs:** Checkpoint C
- **Files:** `examples/aquarium/`, `tests/test_examples.py`, `tests/measure_speed.py`

### [ ] Task 16: Build the mountain train

- **Done when:**
  - [ ] A train crosses layered mountains with smoke trailing behind it, and the mouse pushes the smoke.
  - [ ] It meets the same length, fill and speed limits as the city.
  - [ ] Every change it needed in `ascicle/` is in `LOG.md`.
- **Check:** play it and sweep the smoke.
- **Needs:** Checkpoint C
- **Files:** `examples/mountain_train/`, `tests/test_examples.py`, `tests/measure_speed.py`

### [ ] Task 17: Finish the guide and check every success criterion

- **Done when:**
  - [ ] `README.md` has one small working example for each of the six ideas.
  - [ ] All eight success criteria in `SPEC.md` are checked, and the results are reported to you.
- **Check:** copy each guide example into a new file and run it.
- **Needs:** Tasks 14, 15 and 16
- **Files:** `README.md`

### Checkpoint D: V1 is done

- [ ] You have watched all five examples.
- [ ] You have written a small scene of your own using only the guide.
