# Spec: Ascicle, a framework for ASCII scenes — V1

Status: approved

## Objective

Build a Python framework for making rich, moving ASCII scenes in the terminal: a coffee cup, a solar system, a city with cars, an aquarium, mountains, a train, an autumn day.

**The user** is someone writing a scene. They describe what is in it and how it moves. They never deal with terminal codes, shading, frame timing, layers or mouse signals. If they do look underneath, the code there is just as easy to read.

**Success** means a new scene takes one short file, or a small folder, and its picture is so full and well shaded that from a distance it reads as an image, like the coffee cup does today.

## How it feels to use

A complete scene:

```python
from ascicle import Backdrop, Ball, Box, Group, Particles, Scene


def main():
    scene = Scene()
    scene.add(Backdrop(top="navy", bottom="purple"))
    add_cars(scene)
    scene.play()


def add_cars(scene):
    for x in range(-90, 90, 45):
        scene.add(make_car(x))


def make_car(x):
    car = Group(x=x, y=88, layer=2)
    car.add(Box(width=22, height=7, colour="red"))
    car.add(Box(y=-6, width=12, height=6, colour="blue"))
    car.add(Ball(x=-7, y=4, width=6, height=6, colour="grey"))
    car.add(Ball(x=7, y=4, width=6, height=6, colour="grey"))
    car.add(Particles(x=-12, y=2, per_second=8, lifetime=(0.5, 1), speed_x=(-8, -4), size=2, colour="grey"))
    car.every_frame(drive)
    return car


def drive(car, scene):
    if scene.mouse.is_near(car, distance=20):
        return

    car.x += 30 * scene.seconds
    has_left_screen = car.x > scene.right + 15
    if has_left_screen:
        car.x = scene.left - 15


main()
```

### Why this style

| Library | What we take | What we leave |
|---|---|---|
| Ursina | Everything is a thing with a position. You attach behaviour to the thing itself. | 3D, cameras, colliders |
| Manim | Small shapes grouped into a bigger one that moves as a whole. Functions attached to a thing run every frame. | Every scene being a class |
| KAPLAY | Particles described with plain ranges, such as `lifetime=(3, 5)`. | Building things from lists of components |
| Pygame Zero | Almost no setup. Moving things and drawing them are separate jobs. | Magic function names that run on their own |
| ReportLab | Add things in a normal `for` loop, then make one final call. | — |
| asciimatics | Proof that particles work well in a terminal. | Separate effect, emitter and particle classes. We use one: `Particles`. |

## What the framework offers

### One idea, six rules

**Everything is a thing with a place and a size.** What you can do to a ball, you can do to a train and to a whole scene. `LEARN.md` teaches the framework from this idea.

1. Every thing has a place and a size.
2. You say where, and the thing works out the numbers: `bike.stand_on(road)`.
3. Without `seconds` it happens at once. With `seconds` it goes there slowly. `forever` repeats that step without end.
4. Things in a group move together.
5. What you add last is in front. Only an `orbit` passes in front and behind by itself, and the sky is always behind.
6. If something cannot be done, it tells you.

### Space

- The space from `y=0` to `y=100` always fits in the window. A tall, narrow window shows more above and below: `scene.top` and `scene.bottom` are the real edges.
- `x=0` is the middle. `scene.left` and `scene.right` are the edges, so wider terminals show more.
- Shapes keep their proportions at any terminal size: a ball is always round.
- A thing inside a group is placed relative to that group.

### Few or many letters

The person watching chooses how many letters fit, with their window and font size. The scene never does.

- A scene is written once, in scene units, and shows the same picture at any size. More letters add detail, never more space from top to bottom.
- `scene.play()` has no setting for rows, columns or quality. Only `scene.play_small()` takes a size. When the window or font size changes while a scene plays, the picture fits itself again.
- From 80x24 up to 100 rows, every scene stays recognisable and under 67 ms per frame. Beyond that it still works, but may be less smooth.
- The framework asks the terminal how tall and wide a letter really is, so a ball stays round with any font or line spacing. If the terminal does not say, a letter counts as twice as tall as wide.
- `Text` is for words and is always one character per letter. A drawing made of letters has a size in scene units, like any shape.

### Shapes

| Shape | Good for |
|---|---|
| `Backdrop` | Sky, space, water: a full-screen blend from one colour to another |
| `Ball` | Planets, wheels, bubbles, cups seen from above; width and height may differ |
| `Box` | Buildings, windows, train carriages |
| `Ring` | Orbits, handles, planet rings |
| `Polygon` | Mountains, roofs, fish, trees |
| `Stars` | Night skies |
| `Text` | Signs and labels |
| `Sprite` | Drawings made of letters: cruisers, fish, birds |
| `Drawn` | Anything else: the user gives a function that returns the light at a point |

Every thing has a place, a size and a `layer`, and the tools work on all of them. `Backdrop` and `Stars` fill the screen, so they are made without `x` and `y`. `Text` keeps its size. Groups also have `flipped` to face the other way. Shapes also have:

- `colour`: a name such as `"red"`, or a list of names or terminal colours from dark to bright. In a list, a name stands for its middle tone.
- `brightness`: from 0 to 1.
- `flat`: even light, for walls and signs.
- `lit_by`: the thing that lights it. When one circles the other, light also comes from the front and from behind. Otherwise light comes from the upper left.
- `glow`: how far light spreads around the shape, for suns, lamps and headlights.
- `grain`: how rough the surface looks, for rock, concrete and planets.
- `letters`: the letters it is made of, from dark to bright, for rough things.
- `outline`: the colour of a line around it, only for `Box` and `Polygon`.

Edges are smoothed.

Higher layers are in front. On the same layer, the thing added last is in front.

### Full control

Ease comes first, but nothing is locked away. Like ReportLab's canvas beneath its flowables:

- `Canvas` writes exact characters in exact colours at any place, and can be redrawn by hand every frame.
- `Drawn` turns any function into a shape.
- `particles.alive` lets the user steer every particle.

### Particles

| Setting | Meaning |
|---|---|
| `x`, `y`, `width`, `height` | The area where particles are born |
| `per_second` | How many are born each second |
| `lifetime` | How long each one lives |
| `speed_x`, `speed_y` | Starting speed |
| `gravity` | Pull downwards; negative floats up |
| `sway` | Side-to-side drift |
| `size`, `growth` | Starting size, and how fast it grows |
| `thickness` | How solid each particle looks |
| `colour` | Same as for shapes |
| `pushed_by_mouse` | Whether the mouse stirs them |
| `letters` | Its own letters. A thick cloud then hides what is behind it; without them it only makes it brighter |

`lifetime`, `speed_x`, `speed_y` and `size` accept one number, or a range such as `(3, 5)` from which each particle picks its own value.

Particles are born where their group is, then stay behind when it moves, so smoke trails after a train.

### Movement and mouse

- `thing.every_frame(function)` calls `function(thing, scene)` on every frame.
- `thing.on_click(function)` calls `function(thing, scene)` when the thing is clicked.
- Tools belong to the thing: `move_to`, `shift`, `next_to`, `stand_on`, `rotate`, `scale_to`, `slide`, `orbit` and `edges`. Left, right, up and down mean what you see on the screen, also inside a turned or flipped group.
- The newest movement wins over an older one that changes the same thing.
- `scene.wave(seconds)` goes smoothly from -1 to 1 and back, for anything that sways or floats. `scene.pace` slows or speeds up the tools and particles.
- `scene.seconds` is the time since the last frame. `scene.time` is the time since the start.
- `scene.mouse.x` and `scene.mouse.y` use scene units. `scene.mouse.is_down` says whether a button is held.
- `scene.mouse.is_over(thing)` and `scene.mouse.is_near(thing, distance)` are false until the mouse first moves.
- `scene.mouse.way_to(thing)` gives the way from the mouse to the thing as two numbers with length 1, counted as the thing's own `x` and `y`, so it is right inside groups. It is `0, 0` until the mouse first moves.

### Playing

- `scene.play()` runs until Ctrl+C, then leaves the terminal exactly as it was, even after an error or a kill signal.
- `scene.play_small(columns=38, rows=14, below="Good evening.")` plays in a small box between the lines of text, leaves the last picture there, and the program carries on. The text in `below` is optional and shows under the picture from the start. In a window too low for both, the picture stands still. When the window gets too small while it plays, it pauses until there is room again. It suits simple scenes with one big subject. It paints no night behind the letters and does not use the mouse. It plays until a key is pressed, and a faint line under everything says so until then. With `seconds=5` it stops by itself, or sooner with a key, and shows no line. The key is not a control: typed letters stay for the prompt. Ctrl+C ends only the animation. A kill signal ends the program. Without a terminal it prints one plain frame.
- `ascicle` greets with a small black hole, one line of text, a first scene to copy and the command for help. `ascicle colours` prints the colour chart. `ascicle examples` opens a menu, from the example with the least code to the one with the most: the arrows move, Enter plays, Ctrl+C in a scene comes back to the menu, and `q` leaves. `ascicle examples city` plays one straight away. Without a terminal, or in a very low window, the menu is a plain list of names. `ascicle help` shows all commands and where to read more, on less than one screen. An unknown command gets one plain sentence. `python -m ascicle` does the same as `ascicle`.
- Any scene run with `--frame 30` prints its 30th frame as plain text and exits.

### Mistakes

A wrong value stops the scene before the screen opens, with one plain sentence. Example: `There is no colour called "rde". Did you mean "red"?`

- A `Group`, `Canvas` or `Scene` has no colour of its own, so setting one says to colour the parts. An author's own class may have a `colour`.
- A function for `every_frame` or `on_click` must be able to take the thing and the scene.
- Not checked: a value with a name that ascicle uses itself, such as `lamp.move = 5`. A check for this broke code that works.

## Tech Stack

- Python 3.14, already set in `mise.toml`.
- Standard library only. Every scene has 67 ms per frame, at 15 frames per second.
- macOS and Linux terminals that show millions of colours, such as Ghostty, iTerm2, Kitty and VS Code.

## Commands

Run from the project folder:

```
Install once:       python -m pip install -e .
Pick an example:    ascicle examples
Play one example:   ascicle examples city
Print one frame:    python ascicle/examples/city/main.py --frame 30
Play one part:      python ascicle/examples/city/cruiser.py
```

## Project Structure

```
ascicle/            The framework
  scene.py          What is a scene? Its things, its time and its size
  things/           What can I add? Shapes, groups, particles and text, with their colour and light
  tools/            What can I tell a thing to do? Place, turn, resize and move it
  drawing/          How do things become letters?
  terminal/         How does it play? The window, the keys and the mouse
  commands/         What can I type? `ascicle`, `ascicle colours`, `ascicle examples` and `ascicle help`
  examples/         What is made with it? Seven scenes, and `shared/` with parts that two or more of them use
README.md           The front page
LEARN.md            The one page to start with: rules, things and tools
docs/GUIDE.md       Guide: all the details
docs/LOG.md         What each task taught us and improved
docs/TODO.md        What comes next
```

The examples live in `examples/`, one folder each: `city/`, `solar_system/`, `coffee_cup/`, `aquarium/`, `mountains/`, `train/`, `autumn/`. Every scene starts from its `main.py`, which tells the story. A part is anything worth looking at, changing or using again on its own.

- **A part has its own file**, such as `city/buildings.py`.
- **It runs on its own.** The file ends with a small preview on an empty screen.
- **It can be placed in any scene.** `make_...` builds one thing and returns it, and the scene decides where it goes. `add_...` puts things straight into a scene.

A part starts in its scene's folder. It moves to `examples/shared/` when a second scene wants it.

The folders inside the framework follow four rules:

1. **A folder answers one question**, and its name is the answer.
2. **A folder only uses the ones below it:** `scene.py`, then `drawing/`, then `things/`, then `tools/`. `terminal/` only uses `tools/`. So you can read `tools/` first and never need the rest to understand it.
3. **What two folders need lives in the lower one.** Colours are in `things/`, because things have them and `drawing/` only shows them. Places and corners are in `tools/`, because moving starts there.
4. **Nothing uses `commands/` or `examples/`.** Take them away, and every scene of your own still plays. Only the menu in `commands/` starts the examples.

Files are kept in balance: a folder holds a few related files, never just one, and never a long unsorted list.

## Code Style

Code reads from top to bottom like a description of the task, so that someone who only knows "hello world" can follow it. Plain names, small functions, no comments. The example above shows the target style.

One rule bends: "no mutated arguments". Things in a scene move, so a function given to `every_frame` changes the thing it receives. Only things, the scene and the mouse hold changing data. Shading, colour and picture code takes data in and returns results.

## What Belongs in the Framework

Ascicle stays general however many scenes are made with it.

1. **Scene code stays in the scene.** Nothing about one scene, such as fish, towers or bikes, goes into the framework itself. Behaviour for one scene stays in that scene's folder in `examples/`, and parts that scenes share go in `examples/shared/`. The one exception is the black hole in `commands/`, because `ascicle` can only show what is inside the framework. Nothing else in the framework uses it.
2. **Give tools, not results.** The framework does only its own job: drawing, light, colour, layers, time, movement, particles and the mouse. When scenes need the same thing, that alone is no reason to add it. First ask what they are missing, then add the smallest general tool that lets each scene make it itself. A ready-made tool may join if it is general and spares a beginner something hard, such as maths. If the tools already there are enough, add nothing and show how in the guide.
3. **A tool works on every thing, or it says why not.** `Thing` itself stays small: place, size, layer, clicking and `every_frame`. The tools live in `tools/` and know no shapes. Each kind of thing only tells its outline, and every tool works from that.

For example, fish that flee and birds that scatter both need to know which way is "away". A tool that tells them belongs here. The fleeing and the scattering stay in their scenes.

`LOG.md` says what was missing and which tool was added.

### How a change gets in

Every new idea, improvement or fix takes the same four steps.

1. **Find the need behind it.** Take the scene out of the sentence. "A fish that jumps in a curve" becomes "a thing that moves along a path".
2. **Look at what we have.** If today's tools do it easily, show how in the guide and stop. If it is not the framework's job, or no very different scene would need it, it stays in the scene.
3. **Shape the smallest general tool.** See how other frameworks solve it. The framework does by itself whatever it can, and the author sets only what just they can know. A fix repairs the cause for every scene, not the one where it showed.
4. **The judge decides.** Is it general? Is it easy for a beginner? Does it avoid clutter? One "no" sends it back to step 3, or out.

**The judge** is a fresh agent that did not propose the idea. It gets only this spec, the guide and the idea. A fix that adds no name or setting and changes no picture skips the judge.

`LOG.md` records the verdict and its reason in one line. The user decides how scenes look, and everything under "Ask first" in Boundaries.

## Checking

There are no test files. After a change, run every scene and part with `--frame 30`, then watch the scenes and try the mouse.

## Boundaries

- **Always**: log what each task taught us in `LOG.md`, follow the code style above, run every scene after each task, restore the terminal on exit.
- **Ask first**: adding any package, changing how scenes are written, removing something a scene already uses.
- **Never**: put terminal codes in a scene, put scene code in the framework, add a finished result where a general tool would do.

## Success Criteria

1. All seven scenes play, move and react to the mouse:
   - **coffee_cup**: steam is pushed by the mouse.
   - **solar_system**: glowing sun, shaded planets passing in front of and behind it, stars; clicking a planet does something visible.
   - **city**: rows of lit buildings sliding at different speeds, a small cruiser on a highway; holding the mouse speeds it up.
   - **aquarium**: fish, plants and bubbles; fish swim away from the mouse.
   - **mountains**: layers fading into the distance, clouds and a lake.
   - **train**: crosses the countryside with trailing smoke; the mouse pushes the smoke.
   - **autumn**: a tree, leaves falling gently in the wind, and a path towards the mountains.
2. Every new scene improves the framework, and `LOG.md` records what was found and changed. The last scenes should need few or no changes. This shows the framework works for scenes it was not designed around.
3. Each scene's `main.py` tells its story, and every file is short and easy to read, under 100 lines. A lot of code for something general is a sign that the framework is missing a tool. Scenes use only names imported from `ascicle`, `ascicle.examples.shared`, their own folder and the standard library, and contain no terminal codes.
4. The new cup without steam matches the original character for character at 120x40.
5. In every scene except coffee_cup and solar_system, at least 80% of the screen is filled with visible characters.
6. Every scene averages under 67 ms per frame at 363x100 on this Mac.
7. After Ctrl+C, a kill signal or an error in the user's code, the cursor, colours and typing work normally.
8. Every file in `ascicle/` is under 200 lines.
9. The framework follows all three rules in "What Belongs in the Framework". The final judge checks each one.

## Out of Scope (Deferred)

- An app window or a web page: ascicle is terminal art.
- Placing everything automatically: all scenes would look alike.
- Fading, going to an edge and slow colour changes: later, once the tools have proven themselves.
- Real 3D and a movable camera: not now. The research is in git: `git show dffa450`.
- Keyboard controls: V1 is about the mouse.
- Collisions and physics between things: not needed by any V1 scene.
- Turning photos into ASCII: a separate feature.
- Saving as a GIF or video: a separate feature.
- Sound: a separate feature.
- Windows: needs different terminal and mouse code.
- Publishing to PyPI: this is for personal use for now.
