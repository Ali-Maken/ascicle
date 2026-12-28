# Log

Newest first. Each task lists what we found, what we improved, and what comes next.

## Next

- The train and autumn.
- Ideas: one number to view a whole scene from farther away, a ring that passes behind its planet, stripes and spots.
- A faint line shows above some bright edges against the sky.

## Later: 3D

Starts as its own spec, once 2D passes all of these:

- All seven scenes work, and the last ones needed few or no framework changes.
- A fresh judge finds no serious bugs.
- A beginner makes their own scene using only the guide.

## Tasks 15 and 16: Aquarium and mountains

- Missing: a smooth back-and-forth without sine, for swaying plants. Added: `scene.wave()`. It replaces `bob`.
- Found: things that left the top or bottom never came back. Improved: `wrap_around` works in every direction.
- Found: both scenes were slow. Improved: colours already worked out are remembered. All scenes are faster.
- Found: every few frames Python paused to clean its memory. Improved: it does so far less often, so nothing stutters.
- Found: moving polygons were very slow. Improved: flat ones are filled a line at a time.
- Found: Ctrl+C did nothing when another program started the scene. Improved: it always closes cleanly.
- Found: eight things the guide did not say. Improved: they are in, with a recipe for shying away from the mouse.
- Stayed in the scenes: fleeing fish, sunbeams, ridges, reflections and ripples. The tools were enough.

## A small `Thing`

- Found: movements were piling up in `Thing`. Improved: `slide` and `orbit` have their own file, and `blink` is gone.
- Found: the `earth` colour belonged to one scene. Improved: it lives in the solar system.
- Found: `scene.pace` did not slow particles. Improved: it does.

## Scenes move out

- Found: scenes inside the framework's folder mixed two things. Improved: each scene has its own folder beside it, starting from `main.py`.

## City, seen in the user's own window

- Found: scenes were striped, because only the characters had colour. Improved: the space behind them is painted too.
- Found: colours changed in visible steps. Improved: millions of colours, blended smoothly.
- Found: glow was too bright over water and left a square around itself. Improved: light adds up as it does in real life.
- Found: test pictures looked better than the real terminal. Improved: they copy its font, spacing and size.
- Found: windows and the bike were unreadable blocks. Kept: `Text` is best for tiny things.
- Tests that looked for exact colour codes now check the colours themselves.

## Tasks 13 and 14, first round: Solar system and city

Two builders used only the guide. Both scenes looked great, but both needed their own maths.

- Found: planets could not be lit by their sun. Improved: `lit_by=sun`.
- Found: circling needed sine and cosine. Improved: `earth.orbit(around=sun, ...)`.
- Found: walls looked like pillows. Improved: `flat=True`.
- Found: glow and smoke vanished over dense dark areas. Improved: we compare how bright things look, colour included.
- Found: a glowing ring filled its own hole, and flat rings broke up. Improved: both fixed.
- Found: no dark colours, and numbers were guesswork. Improved: dark names, `fire`, `ocean`, and a chart with `python -m ascicle`.
- Found: everyone wrote stars and "come back on the other side" by hand. Improved: `Stars` and `scene.wrap_around`.
- Found: a sliding city took 54 ms per frame. Improved: 15 ms, because flat boxes are filled in one go.
- Found: things coming back on the other side slowly drifted together. Improved: they keep their distance.
- Found: the rewritten solar system still repeated itself. Improved: `scene.add(sun, earth, moon)` and an `earth` colour.
- Found: skies looked speckled. Improved: colours melt into each other, and a sky can have a `middle` colour.
- Found: glow covered what was behind it. Improved: it mixes in, so a lamp lights up the wall behind it.
- Found: sliding, stopping and blinking were written by hand. Improved: `house.slide(speed=-10)`, `scene.pace` and `light.blink()`.
- Found: dark walls needed colour numbers. Improved: `midnight blue` and friends, and `haze` for far away.
- Found: the city's sky was too bright for a night. Improved: a dark sky, and a `moonlight` colour that shines only near the moon.
- Found: the bike looked best small and simple; the detailed close-up rider was too much. Kept: distance, water and lights make the picture.
- Found: orbits ignored `scene.pace`, and nothing could move gently up and down. Improved: both, with `boat.bob()`.
- Found: 15 things the guide did not say. Improved: they are in, with four recipes.

## Task 12: Mistakes

- Found: 12 common mistakes gave confusing errors or none. Improved: each gets one plain sentence, often with the fix.
- Found: errors in your own functions flashed past after the screen opened. Improved: one frame is rehearsed first.

## Tasks 10 and 11: Glow, grain and polygons

- Found: glow must be soft while its shape stays solid. Improved: everything has a solid and a soft part.
- Found: rough surfaces looked too dark. Improved: grain brightens as much as it darkens.
- Found: a flipped polygon would be lit from the wrong side. Improved: its outline is mirrored, not its light.

## Task 9: Clicking and hovering

- Found: a clicked wheel did not know its car. Improved: every thing knows its group.
- Found: a mouse signal could arrive in two halves and be lost. Improved: the first half waits for the second.

## Tidying up

- Found: 12 framework files and 13 test files in two long lists. Improved: three framework folders, and 7 test files.

## First try by the user

- Found: `python ascicle/examples/street.py` could not find `ascicle`. Improved: install once, then it works from any folder.
- Found: a scene saved beside the project folder would have failed too. Improved: a build tool that avoids it.

## Task 8b: First judge

- Found: particles were invisible over a backdrop. Improved: they show without extra settings.
- Found: tiny things blinked as they moved. Improved: nothing is drawn smaller than one character.
- Found: no way to place an exact character. Improved: `Text` and `Canvas`.
- Found: particles slowed down for no visible reason. Improved: they keep their speed.
- Found: moving water froze. Improved: `Drawn` is redrawn every frame unless `still=True`.
- Found: a flipped `Drawn` did not turn around. Improved: it does.
- Found: a size of 0 crashed. Improved: nothing is drawn.
- Found: dark shapes became see-through. Improved: they stay solid.
- Found: tall windows show more than 0 to 100. Improved: `scene.top` and `scene.bottom`.
- Found: Ctrl+\ broke the terminal. Improved: it closes cleanly.
- Found: `picture.py` was hard to read. Improved: split in two, with named parts.
- Found: beginners had to read the source. Improved: a guide whose examples are tested.

## Task 8: Mouse

- Found: still particles could not be pushed up. Improved: they can now go either way.
- Found: steam pushed down would sink through the cup. Improved: rising particles never turn back.

## Task 7: Particles

- Found: steam takes seconds to build up. Improved: scenes open with particles already flowing.
- Found: following the "no changed arguments" rule costs only 1 ms. Improved: the code follows it.

## Task 6: Coffee cup

- Found: some shapes are too special for ready-made parts. Improved: `Drawn` takes your own light function.
- Result: the cup matches the original character for character.

## Task 5: Speed

- Found: a busy city took 35 ms per frame, mostly redrawing still things. Improved: only changes are redrawn, 9 ms.

## Task 4: Groups

- Found: a bright line above buildings. Improved: edges keep their own colour.
- Found: my first test for it could not fail. Improved: new tests must fail before the fix.
- Found: fish and cars could not turn around. Improved: groups have `flipped`.

## Tasks 1 to 3: First picture

- Found: the drawing loop was nested too deep to read. Improved: `View` hands out the points to draw.
