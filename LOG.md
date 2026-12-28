# Log

Newest first. Each task lists what we found, what we improved, and what comes next.

## Next

- Fix what the judge finds.
- Give full control, like ReportLab's canvas.

## Later: 3D

Starts as its own spec, once 2D passes all of these:

- All five scenes work, and the last ones needed few or no framework changes.
- A fresh judge finds no serious bugs.
- A beginner makes their own scene using only the guide.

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
