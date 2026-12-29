# Tasks: Ascicle V1

Plan: `tasks/plan.md` · Spec: `SPEC.md` · What we learned: `LOG.md`

Every task also requires: `LOG.md` and `README.md` are up to date, all tests pass, and the code follows the code style file.

## Next, in this order

1. [ ] You look at the train and the autumn day while they play. So far they were only judged in still pictures. Does the smoke billow calmly? Do the leaves fall gently? Does the treetop sway smoothly? Does the land slide past at a calm pace?
2. [ ] You make a small scene of your own, using only the guide. Every spot where you get stuck is a gap in the guide, and gets fixed.
3. [ ] You decide whether the branch `more-letters-and-parts` goes into `main`. Everything is committed there.
4. [ ] 3D: first a spec and a plan of its own, then you decide. Nothing is built before that.

Small things left over, none of them urgent:

- A range with one or three numbers, such as `lifetime=(3, 4, 5)`, and `ball.letters = ""` while playing still give a puzzling Python error.
- The judge has not looked again after its findings were fixed. Its own trials were run again instead.
- Ideas that still need the judge: a see-through shape, `grain` that moves along cheaply, standing one thing on another. More ideas are in `LOG.md`.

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
- [x] 16b Calmer mountains. You could not see the lake, and the sky's many colours competed with the mountains
  - Sky: one calm, dark colour that softens towards the horizon, one or two faint clouds, no pink stripes
  - Mountains: the main attraction, with a clear snowy peak and fewer, quieter ranges behind it
  - Lake: a clear shoreline, smooth dark water, a soft simple reflection, no pink specks
  - Clouds that look like clouds, birds that flap
  - Very light rain that ripples the lake, and some moonshine
- [ ] **Next:** you look at the finished mountains, then say whether the train can start
- [ ] 16c The letters make the picture (a framework change)
  - Rule: letters draw everything. Painting behind them is only a rare helper
  - Facts: `letters_audit.md` compares two ASCII games with ours. We take only what beats ours
  - [x] Step 1, light: no painted backgrounds, one nearly black colour behind everything, and shadows are darker letters. `glow` needed no haze
  - [x] Step 2, letters: smooth things keep today's letters. A new setting is for rough things only: your own letters from dark to bright, such as `letters=".:x%#"`
  - [x] Step 3, outlines: `outline="haze"` draws the edges of big, flat shapes with `/ \ ( ) _`. Off unless you ask, because it spoils small and round things
  - [ ] Step 4, scenes: mountains first, then you look. After that the city, aquarium and solar system, one at a time. Quiet, sparse surroundings around a dense subject
  - [ ] Step 5, guide and log: explain letters, outlines and small font sizes. Remove what 16c said about backgrounds
  - Stays the same: how scenes are written, `Text`, `Canvas`, and the coffee cup, which must still match the original letter for letter
  - Each step: a test that fails first, all tests, pictures of all five scenes, and under 67 ms at 240x66
  - Risk: finding edges looks at every neighbour, which costs time. Measured in step 3 before going on
- [x] 16d The detailed cruiser in the city: 38 letters by 11 rows, only ASCII, as in `drafts/cruiser.txt`. The user chose it
  - Fix the headlight that floats ahead, and the leg that gets lost in the engine. Check it while riding
- [ ] 16e Many small letters, up to 100 rows
  - Measured before the speed work, slowest scene: 43 rows 15 ms, 66 rows 32 ms, 86 rows 56 ms, 100 rows 78 ms, 120 rows 224 ms. The limit is 67 ms
  - Fixed: at 120 rows the solar system jumped, because what the framework remembers no longer fit
  - Not measured: how fast the terminal itself draws 230 to 290 KB per frame
  - Verdict: aim for 86 to 100 rows (font 7 or 6). Above that, letters are too small to read and it stops looking like ASCII
  - Also: `Text` shrinks with the font, so birds and fish nearly vanish, and big plain areas stay plain. More rows need more drawing
- **Verdicts**, from "How a change gets in" in `SPEC.md`, all passed by the judge. Build order: font size while playing, `letters`, `Sprite`, `outline`
  - Speed up to 100 rows: framework, no setting. Built
  - Drawings made of letters that keep their size: framework, as `Sprite(small, large, height=11, colour="red")`. The framework picks the version that fits best and always fills the height. Bright above and dark below, unless `flat=True`. A flipped group mirrors it. Parts with their own colours are several sprites in a `Group`
  - `letters`: framework, but only one plain string from dark to bright. `grain` mixes them. If it does not look like rock, think again. No `letters="rock"`: a named material is a finished result. Rock, snow and grass go in the guide as examples
  - `outline="haze"`: framework, a colour instead of `True`, only on `Box` and `Polygon`. Look first whether `letters` already makes edges clear enough
  - Changing the font size while a scene plays: framework, no setting
  - The cruiser itself: scene
- **Order**
  1. Done: speed. Every scene takes 57 ms or less at 100 rows (363x100). The user still tries it in their own terminal (16e)
  2. Done: changing the font size while a scene plays
  3. Done: `letters` for rough things (16c, step 2)
  4. Done: `Sprite` for drawings made of letters
  5. Done: `outline` for big, flat shapes (16c, step 3)
  6. Scenes. Done: all seven
  7. Done: parts like Lego. Every part of every scene has its own file and preview, and fits any scene. The cruiser and highway are in `models/`
  8. Done: guide and log, then the train and autumn
- [x] 17 Train: crosses the countryside, smoke trails behind and the mouse pushes it
- [x] 18 Autumn: a tree, leaves falling gently in the wind, a path towards the mountains
- [ ] **You look at the train and autumn**, see Next

## Phase 5: Final check

- [x] 19 A fresh judge checks the whole framework, and its findings are fixed. The judge also checks the three rules in `SPEC.md`, "What Belongs in the Framework": no scene code inside, tools instead of finished results, a small `Thing`
- [x] 20 Every success criterion in `SPEC.md` is checked and reported
- [ ] You make a small scene of your own using only the guide
