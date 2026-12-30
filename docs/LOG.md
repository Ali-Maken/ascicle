# Log

Newest first. Each task lists what we found, what we improved, and what comes next.

## Next

- A beginner makes a small scene of their own, using only the guide.
- Ideas: one number to view a whole scene from farther away, a ring that passes behind its planet, stripes and spots.
- A faint line shows above some bright edges against the sky.
- Ideas that still need the judge: a see-through shape, `grain` that moves along cheaply.

## Make your own things

- Found: the front page says "make your own", but `LEARN.md` never showed how. It does now, with a lamp made by a function. A class would do the same with more to learn, so it is not taught.
- Improved: colouring a whole group, and a function that takes the wrong number of values, each get one plain sentence.
- Dropped after two reviews: refusing names that ascicle uses itself. It broke code that works.
- Checked: a beginner with only `LEARN.md` made a windmill that worked at once. What they had to guess is now on the page: how to play a scene, where a group turns and grows, and groups inside groups.

## Examples from simple to complex

- Wanted: the menu starts with the simplest example. Improved: it sorts by the amount of code, so a new example finds its own place.

## Ready for GitHub

- The library sits at the top of the project now. `README.md` is a short front page with pictures, and the old one is `docs/GUIDE.md`.
- `LEARN.md` stays at the top, because it is the first thing to read. The notes for building ascicle are in `docs/`.

## The rider sits on the bike

- Found by the user: in the city, the rider jumped up and down while the bike stood still. The two moved at their own pace, and the smallest step is a whole letter.
- Improved: bike and rider are one group. Every five seconds they rise and sink softly together, while the wheels stay on the road.
- The examples menu now says to zoom out first, because more letters make a sharper picture.

## Examples inside the library, with a menu

- Wanted: `ascicle examples` should just work for everyone who installs ascicle.
- Improved: the seven scenes live in `ascicle/examples`. All together they are 60 KB. The moon that two of them share is in `examples/shared`.
- Added: a menu with the arrow keys. It finds every folder with a `main.py`, so a new example shows up by itself. Each example runs as its own program, because several have a file with the same name, such as `sky.py`.
- Found while testing with real keys: Ctrl+C in the menu played the marked scene instead of leaving. Fixed.
- The name is `examples`, not `scenes`: a stranger should see at once that they are for fun and not part of the framework.

## Folders that only use what is below them

- Found: `things`, `picture` and `tools` needed each other in a circle, so none could be understood alone. The cause: what they share was scattered over all three.
- Improved: what two folders need lives in the lower one. Colours and light moved to `things`, corners to `tools`. The four rules are in `SPEC.md`.
- Improved: `scene.py` only holds the scene. Playing it moved to `terminal/playing.py`.
- Renamed: `picture` is now `drawing`, and `greeting` is now `commands`, because it also holds the colours and the help.
- Tried and dropped: folders called `basics`, `maths` and `engine`. The names said nothing, and no such folder was needed.
- Checked: every scene is the same, letter for letter, and so are all messages.

## A help command

- Wanted: help that gets everyone unstuck in ten seconds, without repeating the greeting or `LEARN.md`.
- Found: `python -m ascicle help` gave an ugly error. Improved: `ascicle help` shows the commands and where to read more, and a mistyped command gets one plain sentence.
- The short `ascicle` command is new. The greeting now points only to the help, which points to the rest.
- Not added: a cheat sheet, because it repeats `LEARN.md`. Later, maybe: `ascicle help orbit`, which shows one tool moving.

## Shared parts are really shared

- Found by the user: nobody could tell what belongs in `models`. It held the city's cruiser, in pieces, and its highway. Only the moon was used by two scenes.
- Improved: it is now called `shared` and holds only the moon. The cruiser and highway live in `city/`, side by side, as the locomotive does in `train/`.

## A real Milky Way

- Found by the user: the Milky Way in the solar system was purple fog, not stars.
- Improved: hundreds of tiny stars, crowded where the glow is bright, with dark dust along the middle and a brighter centre on the right.
- Nothing was missing in the framework: `Canvas` holds the stars and `Drawn` the glow. One function gives both their shape.
- The sun's halo is now made of dots and commas too, because a glow keeps the letters it shines on.
- Faster than before, because it stands still and has no `glow` of its own.

## Light from the front and from behind

- Found by the user in their own first scene: a glowing moon circles a planet, and with the moon behind it, the planet's top stayed bright.
- Missing: `lit_by` only knew left, right, up and down. Improved: `orbit` keeps how far in front or behind a thing is, and `lit_by` uses it. Authors write nothing new.
- It also holds for a moon around a planet around a sun, inside groups that grow, and after `move_to` ends an orbit.
- The judge let it in. Changed: only the solar system. Planets in front of the sun are darker, those behind it brighter. The other six scenes are the same, letter for letter, and all are just as fast.
- Not added: one light for a whole scene, such as `scene.lit_by = sun`. The judge said no: it saves a few words, but brings hidden rules about which light wins. A loop does it, and the guide shows how.
- `LEARN.md` now explains light.

## Everything is a thing with a place and a size

- Wanted: a framework you can trust and predict, that starts from one idea and can be taught through its rules and tools.
- Found: the same call did not mean the same everywhere. `Stars` ignored `x`, `Text` ignored `scale`, and a group had no size.
- Improved: every thing, also a group, smoke, the sky and the whole scene, takes the same tools: `move_to`, `shift`, `next_to`, `stand_on`, `rotate`, `scale_to`, `slide`, `orbit` and `edges`. What cannot be done says so in one sentence.
- How it works: each kind of thing only tells its outline. The tools in `tools/` do the rest, so a new shape gets them all for free.
- The critic broke a trial version in eight ways, all from two causes. Improved: directions always mean the screen, and the newest movement wins.
- The final judge broke the real version in six more ways: an old movement ran once more after it was replaced, resizing a moon stopped its orbit, `shift` jumped during a slow movement, `slide` ignored turned groups, `stand_on` missed narrow posts and second legs, and placing before adding went wrong silently. All fixed.
- A newcomer with only one page built a night fair without any sine or cosine. The gaps it found in the page are filled.
- Changed in the scenes: `slide(tree, speed)` is now `tree.slide(speed)`, and `orbit` the same. The old functions are gone, so there is one way to do it.
- Checked: all seven scenes are the same, letter for letter, in three window sizes, and just as fast.
- Speed: a turning wheel is quick, but zooming a whole scene slowly draws everything again. That takes 28 to 85 ms in a normal window and up to 455 ms at 363x100.

## Later, maybe: 3D

- The user decided on 2026-12-29 not to do 3D now. Nothing was built. The spec, plan and trials are in git: `git show dffa450`.

## Cleaning up

- The user wants the project simple. Removed: all tests and their tools, the task files, drafts and pictures. Everything but the pictures is still in git, in commit `dffa450`.

## A black hole in the greeting

- Wanted: a black hole like the one in Interstellar, with real physics. It takes the place of the atom, which is in git: `git show e09e06d`.
- Improved: the path of the light is worked out for every letter. The arch over the top and the bowl below come out by themselves; nobody drew them.
- Real: the bent light, the speed of the gas, its heat, and the brighter side that comes towards us. Softened only at the end, when light becomes letters.
- Chosen by hand: the size and life of the clouds, the colours, the speed of time, and how wide and bright the thin ring is. Left out: a spinning hole, and the time light needs to reach us.
- Found: a very large window was too slow. Improved: the light path behind each letter is remembered, because it never changes.
- Found: the gas looked like smooth bands, and very thin streaks looked like static. Improved: small clouds, several rings wide. The inner side moves faster, so each cloud gets pulled into a wisp, fades, and a new one is born.
- Found: most of the gas was too dark, so it stayed brown whatever the colours were. Improved: more light in the dim parts, and colours from deep red through orange and gold to white.
- The first scene to copy is now a planet with a moon, because a still ball does not show that things move.
- Next: a trial with several letters for the same brightness. The largest window takes about 60 of the 67 ms, so it has to stay light.

## A small greeting

- Wanted: `python -m ascicle` shows a small moving atom, a line of text and the colours, without taking the whole window.
- Missing: a scene could only fill the window. Added `scene.play_small(columns, rows, seconds)`, which plays between lines of text and lets the program carry on.
- The judge let it in with changes: its own method instead of settings on `play()`, one still picture when there is no terminal, and a kill signal that ends the program.
- Found by the user: the text came only after the animation, which felt stuck. Added `below`, text that shows under the picture from the start. The judge let it in, with a still picture for low windows.
- Found by the user: the atom looked hollow. Improved: more and bigger balls in the middle, glowing electrons and a faint electron cloud.
- Found by the user: no commands could be typed while the atom moved. Improved: any key stops it at once, and the letters land in the prompt. Without `seconds`, a scene now plays until a key is pressed, with a faint line that says so.
- The judge let it in. Not taken over: dropping Enter or Space when they stop the scene, because a program cannot look at a key without taking it, and the first letter of a command would be lost.
- Found by the user: zooming in and out while it moved left a trail of letters. The room was only checked at the start, so in a smaller window every frame pushed lines out at the top. Improved: it pauses while there is no room.
- The atom lives in the framework as the one exception, by the user's choice. Its tilted paths are its own code, because only the atom needs them.
- The colours moved to `python -m ascicle colours`. The greeting shows a first scene to copy instead, because naming a command and showing its result says the same thing twice.

## Colour names instead of numbers

- Found: scenes had 92 colour numbers that a beginner cannot read. `[60]` was already called `haze`, but lists took no names. Improved: a list may hold names, and each stands for its middle tone.
- Added: pale haze, sea blue, soft blue, pale blue, soft purple and soft red. Each is used by at least two very different scenes.
- The judge let it in with changes: fewer and truer names, and a chart that shows the tone each name has in a list.
- Not added: soft brown, amber, indigo and soft grey, because only one scene wants them.
- Now 40 numbers are left, for special mixes such as Saturn's. Colour 58 stays a number, because "dark brown" looks olive there.
- Checked: every scene is the same, letter for letter and colour for colour.

## A review of all the code

- Found: a tab in a drawing, or a line break in `letters`, broke the picture. Improved: each gets a plain sentence.
- Found: `wrap_around` moved visible things inside a group. Improved: it goes by the place on the screen.
- Found: the cruiser counted `scene.pace` twice, so its smoke got three times as thick at full speed. Improved: the framework alone counts it.
- Found: drawing a shape changed its light direction. Improved: drawing changes nothing.
- Found: two scenes had their own moon. Improved: one moon in `models`.
- Tidied: the lake, the snow, the city's windows, and settings that were added after making a thing.
- Checked: no scene changed, letter for letter, at three sizes.

## Two small fixes and a comparison tool

- Found: `lifetime=(3, 4, 5)`, and empty `letters` while playing, gave puzzling errors. Improved: each gets a plain sentence.
- Found: the script that compares scenes was lost with its temporary folder. Improved: `python -m tests.compare_scenes` is part of the tests, and takes 8 seconds.

## Task 19: The final judge

- A fresh judge read everything and tried to break it. All three rules pass. The verdict: not ready for a beginner until one serious bug and the silent mistakes are fixed.
- Serious, fixed: a click function that adds another click function froze the scene.
- Fixed: two quick clicks on a thing that removes itself, and a thing that still belonged to its old group after it was taken out.
- Now explained in a plain sentence: the same thing added twice, a group inside itself, wrong colours such as `(255, 0, 0)`, emoji, a `Drawn` function without `return`, a range where one number is needed, one drawing where a list is needed, and 0 for `seconds` or `loop`.
- Now simply works: `Text(5)`, corner points as lists, and `scale = 0` to hide anything.
- Guide: a lamp you can switch, how to hide and stop things, what lies behind what, which settings a `Sprite` takes, and honest words about how wide 300 is. The window and fish recipes now follow the guide's own advice.
- Found while fixing: a drawing of one row looks doubled when it is stretched over two.
- Left as it is: changing a colour list in place is not noticed. Give the thing a new list instead. Copying every list in every frame would slow all scenes down.
- Idea for the judge: a see-through shape, for beams of light and glass.

## Tasks 17 and 18: The train and the autumn day

- Built at the same time by two builders who had read only the guide, both from parts.
- Found: smoke in front of hills only made the hills brighter, so the train's smoke was 26 balls moved by hand. Improved: `Particles(letters=...)`, where a thick cloud hides what is behind it. The judge let it in, without any extra setting.
- Found: a thing inside a group could not know which way the mouse is. Improved: `scene.mouse.way_to(thing)`. The judge let it in with changes: length 1, right in turned-around groups, and the only way the guide teaches.
- Found: `puff.size = 1.2` broke a shape, because shapes used that name inside. Fixed for every shape.
- Guide: how to size a drawing, three versions of a sprite, and that `grain` is slow on big moving things.
- Not added: leaves as particles with drawings, a ribbon for paths, a ready-made sway, a horizon for `Backdrop`, an outline on top only. The scenes made these easily with what is there, or only one scene wants them.
- Ideas: `grain` that moves along without being worked out again, and a way to stand one thing on another.

## Code quality check

- Found: `Sprite(drawings)` without the `*` gave a puzzling Python error. Improved: it now says to write `Sprite(*drawings)`.
- Two files had each other's name. `picture/outline.py` now draws outlines, and `things/corners.py` holds the maths of polygons.
- Drawing a shape was one long function with three jobs. It is now three short ones.
- Every scene stayed the same, letter for letter, at three sizes, and just as fast.

## Task 16c: The aquarium and solar system in letters

- Big fish: scales, stripes, fins and an eye, as four sprites in two sizes. Plants: leaves on a stem. Sand and nearer hills, the sun and the planets: their own `letters`. Nothing changed place or size.
- Found: a shape placed on top of a sprite, such as an eye, slips off in small windows. Draw such details in the sprite's own grid.
- Found: a space in `letters` makes holes. Leaves need to overlap by a row, or their stem breaks in small windows.
- Found: low power mode makes every scene twice as slow. Measure at full power.
- No framework change was needed.

## Parts like Lego: every scene

- Split the mountains, aquarium, solar system and coffee cup: 22 parts, each in its own file with a preview.
- The mountains, aquarium and coffee cup stayed the same, letter for letter, at three sizes.
- Found: Saturn's ring was loose in the scene, so it stayed the same size while Saturn came nearer and went away. Now it belongs to Saturn and grows and shrinks with it. Nothing else in the solar system changed.
- Found: a preview can use another part, such as the real sun beside each planet.
- No framework change was needed.

## Parts like Lego: the city first

- The user wants to look at each part alone, as with models in Blender, and to use parts in other scenes.
- Rule: a part has its own file, runs on its own, and can be placed in any scene. No framework change was needed.
- Tried first: the city's bike and highway in the aquarium. Two things were in the way: scenes could not import from each other, and the highway had a fixed place.
- Built: `models/` with the cruiser and the highway, `make_highway(y, scale, layer)`, and a preview in every city part. The city's picture stayed the same, letter for letter, at three sizes.
- `models/` lies beside the framework, not beside the scenes: Python already looks there, so nothing needs installing.
- The mouse that speeds up the ride stays in the city, because it changes the pace of the whole scene.

## Task 16d: Fewer, bigger towers and a smaller cruiser

- The user found the bike and highway too large and the towers too many. Redrawn: about 7 towers in a row instead of 17, twice as wide. The cruiser and lamps are a fifth smaller, the highway is narrower.
- Found: making the whole cruiser smaller took one setting, `scale=0.8` on its group. Only the drawing for small windows was typed again.
- At 100 rows the cruiser now has as many rows as its detailed drawing, so none repeat and it needs no larger drawing. With tight rows a few letters across are skipped.

## Task 16d: The cruiser rides

- Wheels turn, faster while the mouse is held. The silencer puffs every four seconds. The rider breathes by one letter every two seconds, and the frame rocks a little.
- Found: all of it could be made with `versions`, `wave` and `Particles`. No new tool needed, everything stayed in the scene.
- Found: a drawing that almost fits got doubled letters, such as `dd@@b`. Improved: within a tenth, it is shown as typed.
- Found: small boxes can be two letters wide in small windows, so windows melted together. The city uses `Sprite("#")` instead.
- Limit: one letter is the smallest step. In small windows the rider moves a sixth of the cruiser's height.

## Task 16c to 16e: The city, mountains and aquarium with more letters

- Compared at the same picture size: 43, 72 and 100 rows. Nothing moves or changes size, and 100 rows looks best by far.
- Found: tighter rows would flatten every ball, as letters were taken to be twice as tall as wide. Improved: the terminal is asked for their real shape. The judge passed it.
- Found: things made with `Text` shrank with the font. Redrawn: windows, road lines, birds, rain, small fish, eyes and bubbles are now sprites or shapes.
- Found: a sprite could not flap. Improved: `bird.versions` can change while playing.
- Measured in a real Ghostty window with tight rows: 14 pictures a second at 112 rows, 13 to 15 at 128 rows, out of 15. The terminal itself needs only 2 ms.
- Redrawn: the cruiser, with a small version, a clear leg and a headlight on the handlebar.
- Found: parts of one drawing only line up if every row is equally long, and many editors remove spaces at the end of a line. Not solved yet.
- Next: a sprite larger than its largest version repeats letters. The cruiser needs a version for 100 rows and more.

## Task 16c to 16e: Letters, outlines, sprites and window size

Each was checked by the judge first. It passed one as written and made three simpler.

- Window size while playing. Found: zooming broke the picture. Improved: it fits itself again, with no setting.
- `letters`. Found: everything used the same nine letters. Improved: rough things take their own. The judge turned down mixed sets of letters, and it was right: one string with `grain` looks more like rock than our first try.
- `Sprite`. Found: typed drawings shrank with the font. Improved: they keep their size, may have a small and a large version, are lit from above and turn around.
- `outline`. Found: big shapes had vague edges. Improved: `Box` and `Polygon` can draw theirs with `/ \ _ |`, in a colour of its own.
- Found while trying the city: a tower cut off by the window got sloped edges. Fixed, with a test.
- No scene has changed yet. Trial pictures are in `tasks/drafts`, and the user looks at them first.
- Next: the city and the mountains with these tools. The cruiser needs a small version for 43 rows.

## Task 16e: Speed with many small letters

- Result at 100 rows: slowest scene 69 → 57 ms, solar system 64 → 46, coffee cup 51 → 38, mountains 48 → 34, city 38 → 31. The limit is 67.
- Result at 120 rows: solar system 170 → 71 ms.
- Checked: every letter and colour is the same as before, in five scenes at four sizes.
- Found: every letter was looked up one by one. Improved: the picture is kept in screen order, so nothing is looked up.
- Found: at 120 rows the framework forgot results it still needed. Improved: it remembers twice as many, for about 20 MB more memory.
- Found: both speed tools were too pessimistic, as they cleaned memory more often than real playing does. Improved: they measure what you see, for every scene, at 100 rows.
- Not measured: how fast the terminal itself draws.

## How changes get in

- Found: the rules said what belongs in the framework, but not who decides or how. Improved: four steps in `SPEC.md`, from the need behind an idea to a fresh judge.
- First case, few or many letters. Verdict: framework, no setting. The watcher's window decides, as on a web page, and the scene is written once.
- Found: that promise is broken in three places. Scenes are too slow at 100 rows, typed drawings shrink with the font, and the size is read only at the start. Next: fix them in that order, as in `tasks/todo.md`.
- Turned down: `letters="rock"`. A named material is a finished result, so it becomes an example in the guide.

## Task 16c: The letters make the picture

- Tried and taken out: brighter colours behind the letters. Scenes looked fuller, but the backgrounds did the work, not the ASCII.
- Learned from two ASCII games, compared in `tasks/letters_audit.md`. We take only what beats ours.
- Step 1, light. Found: shadows were thin, bright letters. Improved: they are darker letters.
- Step 1, light. Found: colour was painted behind every letter. Improved: one nearly black colour behind everything, and about 30 lines less code.
- Found: glow that never changed was worked out again every frame. Improved: it is remembered.
- Speed: every scene takes 35 ms or less at font size 9. The solar system took 82 ms before.
- Next: scenes look emptier until they get letters for rough things and outlines, steps 2 and 3.

## Task 16b: Calmer mountains

- Found: many sky colours hid the mountains, and the lake had no edge. Redrawn: one snowy peak, a dusk sky, a dark shoreline, smooth water.
- Found: reflections needed no special maths. Improved: the guide shows how to turn an outline upside down.
- Found: round shading turns black against a dark sky. Improved: the guide says how to build clouds from flat balls.
- Found: clouds were bars and birds were single letters. Redrawn: puffy clouds, and birds that flap.
- Added: very light rain with a ripple where each drop lands, and a moon with its light on the water.
- Found: rain needs to know where each drop lands. `Text` drops and `Ring` ripples were enough, so no new tool.
- Stayed in the scene: everything. The framework's code did not change.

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
