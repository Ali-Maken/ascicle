# Tasks: Ascicle V1

Plan: `tasks/plan.md` · Spec: `SPEC.md` · What we learned: `LOG.md`

Every task also requires: `LOG.md` and `README.md` are up to date, all tests pass, and the code follows the code style file.

## Done

- [x] 1 to 5: a first picture, colour, layers, groups, speed
- [x] 6 to 8: the coffee cup, steam, pushing steam with the mouse
- [x] 8b: fixes from the first judge, `Text`, `Canvas`, the guide
- [x] 8c: installing, and tidy folders
- [x] 9: hovering and clicking
- [x] 10 and 11: glow, rough surfaces, polygons
- [x] 12: mistakes explained in plain words

## Phase 4: Scenes

Builders start only when you say so. Their instructions are in `builder_brief.md`.

Each scene has its own folder beside `ascicle`. It is built by an agent that has only read the guide, like a beginner. It reports where it got stuck. Then the framework is improved, and the scene is redone if needed.

Every scene: `main.py` tells the story, every file is under 100 lines, only `ascicle` and the standard library, under 67 ms per frame at 200x60, reacts to the mouse. All but the solar system fill at least 80% of the screen.

- [x] 13 Solar system: a glowing sun, shaded planets passing in front and behind, stars, clicking a planet does something visible
- [x] 14 City: a bit far away, rows sliding at different speeds, many lights, a small cruiser on a highway, holding the mouse speeds it up
- [x] 14b: smooth colours behind every character, and each scene in its own folder
- [x] 14c Movements get their own file, once you approve the before and after
- [x] 15 Aquarium: fish that swim away from the mouse, plants, bubbles
- [x] 16 Mountains: layers fading into the distance, clouds, a lake
- [ ] **Next:** 16b Calmer mountains. You could not see the lake, and the sky's many colours competed with the mountains
  - Sky: one calm, dark colour that softens towards the horizon, one or two faint clouds, no pink stripes
  - Mountains: the main attraction, with a clear snowy peak and fewer, quieter ranges behind it
  - Lake: a clear shoreline, smooth dark water, a soft simple reflection, no pink specks
  - Show you the picture before anything else starts
- [ ] 17 Train: crosses the countryside, smoke trails behind and the mouse pushes it
- [ ] 18 Autumn: a tree, leaves falling gently in the wind, a path towards the mountains
- [ ] **You look at all four**

## Phase 5: Final check

- [ ] 19 A fresh judge checks the whole framework, and its findings are fixed. The judge also checks the three rules in `SPEC.md`, "What Belongs in the Framework": no scene code inside, tools instead of finished results, a small `Thing`
- [ ] 20 Every success criterion in `SPEC.md` is checked and reported
- [ ] You make a small scene of your own using only the guide
