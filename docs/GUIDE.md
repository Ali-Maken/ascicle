# The ascicle guide

**New here? Read [LEARN.md](../LEARN.md) first.** It is one page with the rules, the things and the tools. This guide has the details.

Install it once. After that it works from anywhere:

```
python -m pip install git+https://github.com/Ali-Maken/ascicle
```

Do you want to change ascicle itself? Download the project and run `python -m pip install -e .` in its folder instead.

Then type `ascicle` for a greeting, `ascicle examples` to pick a finished scene and watch it, and `ascicle help` for everything else.

Save this as `my_scene.py` and run `python my_scene.py`:

```python
from ascicle import Backdrop, Ball, Scene

scene = Scene()
scene.add(Backdrop(top="black", bottom="navy"))
scene.add(Ball(y=50, width=40, height=40, colour="orange"))
scene.play()
```

Press Ctrl+C to stop. Add `--frame 30` when you run it to print one still frame.

## Where things go

- `x=0` is the middle. `y=0` is the top, `y=50` the middle and `y=100` the bottom.
- `scene.left`, `scene.right`, `scene.top` and `scene.bottom` are the real edges of your window. A wide window shows about -85 to 85.
- `x` and `y` are the centre of a thing. For a `Group` and a `Polygon`, they are the point you count the parts or corners from.
- A higher `layer` is in front. On the same layer, the thing added last is in front. Inside a group, `layer` only sorts the parts of that group.
- `ball.scale = 0` hides a thing and `ball.scale = 1` brings it back.
- Whatever you leave empty stays black.
- Shapes hide what is behind them. Only `glow` and particles let it shine through. To keep the stars in front of a beam of light, give the beam `layer=-99.5`: `Stars` are on -99 and `Backdrop` on -100.

## Shapes

| Shape | Made with |
|---|---|
| `Backdrop` | `top`, `bottom` and, if you like, `middle`: colours that melt into each other |
| `Stars` | `count`; they twinkle by themselves |
| `Ball`, `Box` | `width`, `height` |
| `Ring` | `width`, `height`, `thickness` (at least 2 looks best) |
| `Polygon` | corner points around its own centre: `Polygon([(-20, 10), (0, -15), (20, 10)], y=50)` |
| `Text` | the words: `Text("OPEN", y=20)`. Write downwards with `"O\nP\nE\nN"`. Letters are always one character big, and spaces are see-through. Emoji do not fit, because they are two wide. Change the words with `sign.text = "CLOSED"`. Text stays readable in a flipped group |
| `Sprite` | a drawing you type: `Sprite("><>", y=50, height=5)`. It keeps its size however small the letters are, and turns around in a flipped group |

`Ball`, `Box`, `Ring`, `Polygon` and `Drawn` share these settings:

| Setting | Meaning |
|---|---|
| `x`, `y`, `layer`, `scale` | Where it is and how big |
| `colour` | A name or a list, see below |
| `brightness` | 0 to 1. At 0 it is solid black, not invisible |
| `flat` | `True` gives even light, for walls, windows and signs. Otherwise it looks round |
| `glow` | How far light spreads around it and onto what is behind, for suns, lamps and headlights. Try 10 to 30 |
| `grain` | How rough it looks, 0 to 1, for rock, trees and planets |
| `lit_by` | The thing that lights it: `lit_by=sun`. When one circles the other, the light also comes from the front and from behind. Otherwise light comes from the upper left |
| `letters` | Your own letters from dark to bright, for rough things, see below |
| `outline` | A colour for a line around it: `outline="haze"`. Only for `Box` and `Polygon`, best on big, flat ones |

`Backdrop` also takes `brightness` (0.35 if you leave it out) and `layer`. `Stars` and `Text` also take `colour` and `layer`. `Sprite` takes `x`, `y`, `layer`, `scale`, `height`, `colour`, `brightness` and `flat`.

## Colour and brightness

See every colour with `ascicle colours`:

- black, grey, white, cream, brown, red, orange, yellow, green, teal, blue, navy, purple, pink
- dark grey, dark brown, dark red, dark green, dark teal, dark blue, for night and shadows
- midnight blue, midnight teal, midnight red, midnight purple, midnight grey, which stay dark however bright the light, for walls and roads at night
- haze, pale haze, sea blue, soft blue, pale blue, soft purple, soft red: one steady tone each, for quiet and far away things
- moonlight, for a moon with `glow=40` that shines softly into a dark sky
- fire and ocean, which change colour from dark to bright

Light decides two things at once: the character, from `.` through `:-=+*#%` to `@`, and how bright its colour is. Shadows are dark letters. Nothing is painted behind the letters: they make the whole picture, in front of one nearly black night.

Put names in a list to choose the tones yourself, from dark to bright: `colour=["midnight blue", "haze"]`. In a list, every name is one tone. So `"orange"` runs from dark to bright, while `["orange"]` is one steady orange. The chart shows the tone each name has in a list.

A named colour or a list changes smoothly from dark to bright. Your terminal must show millions of colours, as Ghostty, iTerm2, Kitty and VS Code do.

For colours that have no name, use the numbers from the chart, also mixed with names: `colour=[52, 124, 203]`. Dim things, with a light under 0.75, are shown a little darker than that. `Text` is always exact.

## Make it look like a picture

The smaller the characters, the more of them fit, and the more a scene looks like a real picture. Your terminal decides their size, not the scene.

1. Start the scene. It fills the window by itself.
2. In Ghostty and iTerm2, press Cmd and `-` a few times to make the letters smaller. The picture fits itself again each time. Up to 100 rows, every scene stays smooth.
3. Afterwards, press Cmd and `0` to go back to your normal size.

Everything keeps its size and place: a mountain only gets more detail. The one exception is `Text`, so use `Sprite` or a small `Box` for things such as birds and windows.

Less space between the rows makes it look even more solid. This opens a scene in its own Ghostty window, with small letters and tight rows, and leaves your settings alone:

```
open -na Ghostty --args --window-save-state=never --maximize=true --font-size=8 --adjust-cell-height=-25% -e "$(which python)" "$PWD/main.py"
```

Make wide things such as water 300 wide. That fills every normal window, up to three times as wide as it is tall. For a low, wide strip of a window, take more. A width worked out from `scene.right` stays as it was at the start.

## Letters that look like the material

Every shape uses `.:-=+*#%@`, from dark to bright. That is best for smooth, round things. For rough things, choose your own letters and add `grain`, which mixes them:

```python
from ascicle import Polygon, Scene

scene = Scene()
mountain = [(-60, 30), (0, -30), (60, 30)]
scene.add(Polygon(mountain, y=50, colour="haze", flat=True, brightness=0.6, grain=0.8, letters=";:/x%#", outline="grey"))
scene.play()
```

Letters that work well: rock `;:/x%#`, snow `%8#WM@`, far hills `.,:;/`, snow in the shade `=xn%#&`.

## Draw with letters

A `Sprite` is bright at the top and darker below, or evenly lit with `flat=True`. When the window has few letters, a large drawing gets squeezed. So you may give a small one too, or even three, and the one that fits best is shown:

```python
from ascicle import Scene, Sprite

small_fish = "><>"
large_fish = r"""
\8b   .d8888b.
 \88888888888(O)8b
 /8888888888888P'
/8P   'Y888P'
"""

scene = Scene()
scene.add(Sprite(small_fish, large_fish, y=50, height=14, colour="orange"))
scene.play()
```

- One sprite has one colour. For more, put several in a `Group`, one for each part. Give them the same number of rows and equally long rows, with spaces where the other parts are.
- A letter is about twice as tall as wide, so 10 rows of 40 letters look twice as wide as tall. Give all versions the same proportions. A drawing of 10 rows with `height=10` fits a window of 100 rows exactly.
- Start the drawing with `r"""`, so that `\` stays as you typed it. Use spaces, not tabs.
- Change the drawing while playing with `bird.versions = [small_wings_down, large_wings_down]`.
- Heavy letters such as `@ # 8 %` look solid and stay good when they are stretched. Round letters such as `d b Y P ( )` make good edges.

## Place and move things

These tools work on every thing: a ball, a group, the stars, the whole scene.

| Tool | Meaning |
|---|---|
| `ball.move_to(x=40, y=60)`, `ball.move_to(sun)` | To a place, or to another thing |
| `ball.shift(right=10, down=5)` | A bit further |
| `lamp.next_to(house, side="left", gap=2)` | Beside another thing: right, left, above or below |
| `house.stand_on(hill)`, `bike.stand_on(road, at="middle")` | With its foot on another thing |
| `wheel.rotate(45)`, `wheel.scale_to(2)` | Turned or resized around its own place |
| `house.edges.left` | Where it ends on the screen. Also `right`, `top` and `bottom` |

- They work at once. Add `seconds=3` to go there slowly: `balloon.shift(down=-60, seconds=20)`. Add `forever=True` as well to keep going: `wheel.rotate(360, seconds=10, forever=True)`.
- A new movement takes the place of an old one that moves the same way.
- Add both things to their group or scene first, then place one beside the other.
- To swing something, set its `angle` in your own function: `sign.angle = 10 * scene.wave(seconds=4)`.
- `stand_on` never lets a foot hang in the air: on a slope, a wide house sinks in a little.
- `Sprite` and `Text` cannot rotate, and `Text` keeps its size, because terminal letters always stay upright and one letter high.

For your own movement, write a function and give it to `every_frame`:

```python
from ascicle import Ball, Scene


def roll(ball, scene):
    ball.x += 20 * scene.seconds


scene = Scene()
ball = Ball(y=50)
ball.every_frame(roll)
scene.add(ball)
scene.play()
```

- `scene.seconds` is the time since the last frame. `scene.time` is the time since the start.
- `house.slide(speed=-10)` slides for ever and comes back on the other side. Place a row from -150 to 150 to fill every normal window. `house.speed = 0` stops it. For a few things that should come back sooner, `loop=220` is just wider than most windows. Change `house.speed` whenever you like. In a group with `scale=2`, it slides twice as fast, because the whole part grows with it.
- `scene.pace = 0.5` halves the speed of particles and of every tool that moves things, and 0 stops it.
- `scene.wave(seconds=4)` goes smoothly from -1 to 1 and back, for ever. Use it for anything that sways, floats or breathes: `boat.y = 50 + 2 * scene.wave(seconds=4)`. `delay=1` lags a second behind, so a plant bends from the bottom up.
- `scene.wrap_around(ball, margin=10)` brings a thing back on the other side once it has left the screen, sideways or up and down.
- `earth.orbit(around=sun, width=100, height=30, seconds=20)` circles another thing, passing in front and behind. `start=0` begins on the right, `0.25` in front, `0.5` on the left and `0.75` behind. Negative `seconds` circles the other way.
- `scene.add(sun, earth, moon)` adds several things at once. `scene.remove(ball)` takes one away.
- A thing can carry your own numbers: write `ball.speed = 20`, then use `ball.speed` in your function. Only `slide` uses `speed` itself.

## Group things

```python
from ascicle import Ball, Box, Group, Scene

car = Group(y=80, scale=2)
car.add(Box(width=22, height=7, colour="red"))
car.add(Ball(x=-7, y=4, width=6, height=6))
car.add(Ball(x=7, y=4, width=6, height=6))

scene = Scene()
scene.add(car)
scene.play()
```

Inside a group, `x` and `y` count from the group's centre. `flipped=True` turns it to face the other way. `car.remove(part)` takes a part away.

## Build from parts, like Lego

Give each part of a scene its own file, and end it with a small preview:

```python
from ascicle import Ball, Box, Group, Scene


def make_lamp(x, y, scale=1, layer=0):
    lamp = Group(x=x, y=y, scale=scale, layer=layer)
    lamp.add(Box(y=-7, width=1, height=14, colour="grey", flat=True))
    lamp.add(Ball(y=-15, width=4, height=4, colour="yellow", glow=10))
    return lamp


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_lamp(x=0, y=80, scale=3))
    scene.play()
```

Save it as `lamp.py`. `python lamp.py` shows only the lamp, on an empty screen. In your scene, write `from lamp import make_lamp`: Python then skips everything under the `if` line.

- A part is anything you want to look at, change or use again on its own: one tower, a moon, a road.
- `make_...` builds one thing and gives it back, so you choose where it goes. `add_...` puts things straight into the scene, such as a whole row of towers.
- Let a part take `x`, `y`, `scale` and `layer`, as far as they make sense. Then it fits into any scene.
- If a part needs a partner, add one to its preview: a planet needs a sun to light it.

Does a second scene want the part? Keep both scenes in one folder, and both can import it.

Pieces of a part are named after it, such as `cruiser_wheels.py`, and need no preview.

## Play it small, between lines of text

`scene.play()` fills the window until you press Ctrl+C. `scene.play_small(...)` plays in a small box where the next line of text would be, and then your program carries on:

```python
from ascicle import Ball, Scene

scene = Scene()
sun = Ball(y=50, width=40, height=40, colour="yellow")
earth = Ball(width=14, height=14, colour="blue")
earth.orbit(around=sun, width=80, height=20, seconds=3)
scene.add(sun, earth)

print("Good evening.")
scene.play_small(columns=38, rows=14, below="Have a nice day.\nSee you tomorrow.")
```

- `columns` is how many letters wide the box is, and `rows` how many lines high. Twice as many columns as rows looks square.
- `below` is text that shows under the picture from the start. `\n` starts a new line. You may leave it out.
- The scene plays until you press a key. A faint line at the bottom says so, and disappears when you do.
- Add `seconds=5` when it should stop by itself, for example in a greeting for every new terminal. A key still stops it sooner.
- Your program waits until the picture stops. Anything you `print` afterwards comes then.
- If the window is too low for the picture and the text together, both appear at once, the picture stands still and nothing waits. If you zoom in too far while it plays, it pauses until you zoom out again.
- Choose one big, simple subject. There are few letters to draw it with.
- Leave out `Backdrop`, and empty places show your terminal's own colour. A dark terminal looks best.
- The mouse does nothing here. What you type while it plays is not lost: it lands in your prompt, or in the next `input()`. Ctrl+C ends only the animation, not the rest of the program.
- When the output goes to a file, it holds one still picture.

The greeting you see with `ascicle` is made this way.

## Particles

```python
from ascicle import Backdrop, Particles, Scene

scene = Scene()
scene.add(Backdrop())
scene.add(Particles(width=200, speed_y=(12, 18), lifetime=(5, 8), sway=3, size=2, colour="white"))
scene.play()
```

| Setting | Normally | Meaning |
|---|---|---|
| `width`, `height` | 0 | Area where they are born |
| `per_second` | 20 | How many are born |
| `lifetime` | 2 | Seconds each one lives; they fade as they age |
| `speed_x`, `speed_y` | 0 | Units per second. Negative `speed_y` rises |
| `gravity`, `sway` | 0 | Pull downwards, drift from side to side |
| `size`, `growth` | 4, 0 | Starting size, and change per second |
| `thickness` | 1 | 0.2 is thin like steam, 3 is solid |
| `pushed_by_mouse` | `False` | `True` lets the mouse blow them around |
| `letters` | none | Your own letters from dark to bright, such as `letters=".:coeO08"` for smoke |

`lifetime`, `speed_x`, `speed_y` and `size` also take a range: with `(5, 8)`, each particle picks its own value between 5 and 8.

Particles make what is behind them brighter, like steam or snow. With `letters`, a thick cloud hides what is behind it, like the smoke of a train.

## Mouse

```python
from ascicle import Ball, Scene


def turn_red(ball, scene):
    ball.colour = "red"


def grow_under_the_mouse(ball, scene):
    ball.width = 50 if scene.mouse.is_over(ball) else 40


scene = Scene()
ball = Ball(y=50, width=40, height=40)
ball.on_click(turn_red)
ball.every_frame(grow_under_the_mouse)
scene.add(ball)
scene.play()
```

| Ask | Meaning |
|---|---|
| `thing.on_click(function)` | Runs `function(thing, scene)` when the thing is clicked. Clicking a part also clicks its group |
| `scene.mouse.is_over(thing)` | The thing is under the mouse, with nothing in front |
| `scene.mouse.is_near(thing, distance=20)` | The mouse is within 20 units of its centre |
| `away_x, away_y = scene.mouse.way_to(thing)` | The way from the mouse to the thing, also inside groups. Add it to `x` and `y` to flee, subtract it to follow |
| `scene.mouse.x`, `scene.mouse.y` | Where the mouse is. Until it first moves, that is the middle of the screen |
| `scene.mouse.is_down` | A button is held |

## Recipes

**A lamp you can switch on and off**

```python
from ascicle import Ball, Scene


def switch(lamp, scene):
    lamp.is_on = not lamp.is_on
    lamp.colour = "yellow" if lamp.is_on else "dark grey"
    lamp.glow = 20 if lamp.is_on else 0


scene = Scene()
lamp = Ball(y=50, width=20, height=20, colour="dark grey")
lamp.is_on = False
lamp.on_click(switch)
scene.add(lamp)
scene.play()
```

Call `on_click` once for each thing. Calling it again adds a second function instead of replacing the first.

**A building with lit windows**

```python
import random

from ascicle import Backdrop, Box, Group, Scene


def make_building(x, height):
    building = Group(x=x, y=100 - height / 2)
    building.add(Box(width=24, height=height, colour="midnight blue", flat=True))
    for window_x in range(-9, 10, 3):
        for window_y in range(5, height, 6):
            building.add(make_window(window_x, window_y - height / 2))
    return building


def make_window(x, y):
    return Box(x=x, y=y, width=1.2, height=2, colour=random.choice(["yellow", "cream", "midnight blue"]), flat=True)


scene = Scene()
scene.add(Backdrop(top="navy", bottom="purple"))
for x in range(-80, 81, 27):
    scene.add(make_building(x, height=random.randint(30, 80)))
scene.play()
```

**Traffic**

```python
from ascicle import Ball, Box, Group, Scene


def make_car(x, y, speed, colour):
    car = Group(x=x, y=y, layer=y, flipped=speed < 0)
    car.speed = speed
    car.add(Box(width=24, height=7, colour=colour))
    car.add(Ball(x=12, width=2, height=2, colour="cream", glow=8))
    car.every_frame(drive)
    return car


def drive(car, scene):
    car.x += car.speed * scene.seconds
    scene.wrap_around(car, margin=15)


scene = Scene()
scene.add(make_car(x=0, y=70, speed=-20, colour="red"))
scene.add(make_car(x=30, y=85, speed=30, colour="blue"))
scene.play()
```

`layer=y` puts nearer cars in front.

**A street that slides past, like in old cartoons**

```python
from ascicle import Backdrop, Box, Scene


def add_row(scene, speed, height, colour):
    for x in range(-150, 150, 30):
        house = Box(x=x, y=100 - height / 2, width=22, height=height, colour=colour, flat=True, brightness=0.8)
        house.slide(speed)
        scene.add(house)


scene = Scene()
scene.add(Backdrop(top="navy", middle="purple", bottom="pink", brightness=0.7))
add_row(scene, speed=-3, height=70, colour="haze")
add_row(scene, speed=-7, height=45, colour="midnight teal")
add_row(scene, speed=-14, height=20, colour="midnight blue")
scene.play()
```

Far rows move slowly and near rows quickly, which makes a flat picture look deep. See `ascicle/examples/city` for a whole city.

**Something that shies away from the mouse**

```python
from ascicle import Backdrop, Group, Scene, Sprite

drawing = r"""
|\ .d88b.
|888888(o)>
|/ 'Y88P'
"""


def make_fish(x):
    fish = Group(x=x, y=50)
    fish.add(Sprite(drawing, height=7, colour="orange"))
    fish.every_frame(swim_away)
    return fish


def swim_away(fish, scene):
    is_scared = scene.mouse.is_near(fish, distance=20)
    if is_scared:
        away_x, away_y = scene.mouse.way_to(fish)
        fish.x += 30 * away_x * scene.seconds
        fish.y += 30 * away_y * scene.seconds
        fish.flipped = away_x < 0


scene = Scene()
scene.add(Backdrop(top="teal", bottom="midnight blue"))
for x in range(-60, 61, 30):
    scene.add(make_fish(x))
scene.play()
```

See `ascicle/examples/aquarium` for a whole school, and `ascicle/examples/mountains` for a lake that ripples.

**A mountain and its reflection**

```python
from ascicle import Backdrop, Box, Polygon, Scene

peak = [(-60, 0), (-25, -25), (0, -50), (30, -20), (70, 0)]
upside_down = [(x, -y * 0.6) for x, y in peak]

scene = Scene()
scene.add(Backdrop(top="midnight blue", bottom="haze", brightness=0.6))
scene.add(Box(y=82, width=300, height=36, colour="dark teal", flat=True, brightness=0.4))
scene.add(Polygon(peak, y=64, colour="white", flat=True, brightness=0.7))
scene.add(Polygon(upside_down, y=64, colour="white", flat=True, brightness=0.4))
scene.add(Box(y=64, width=300, height=3, colour="black"))
scene.play()
```

The dark line at the shore is what makes the lower half look like water. See `ascicle/examples/mountains/clouds.py` for clouds: a few overlapping flat balls, drawn twice, with the darker ones a little lower.

**A planet lit by its sun**

```python
from ascicle import Ball, Scene, Stars

scene = Scene()
sun = Ball(y=50, width=30, height=30, colour="fire", glow=20)
earth = Ball(width=14, height=14, colour="blue", grain=0.5, lit_by=sun)
earth.orbit(around=sun, width=110, height=40, seconds=20)
moon = Ball(width=4, height=4, lit_by=sun)
moon.orbit(around=earth, width=24, height=10, seconds=5)
scene.add(Stars(), sun, earth, moon)
scene.play()
```

The planet is dark when it passes in front of the sun, because we then see its night side. Behind the sun, its whole face is bright.

One sun for many planets is a loop:

```
for planet in [earth, mars, saturn]:
    planet.lit_by = sun
```

A ring such as Saturn's is many small balls, each with its own `start`. See `ascicle/examples/solar_system/saturn.py`.

**Keep it fast.** Things that stand still cost almost nothing. Big moving things cost the most, above all with `glow` or `Drawn`. A `Box` or `Polygon` with `flat=True` is the cheapest. `grain` on a big thing that moves is slow: leave it out there, or let the thing stand still. Moving the whole scene slowly, such as `scene.scale_to(2, seconds=5)`, draws everything again each time: fine in a normal window, jerky in a very large one.

## Go deeper

**Draw anything by hand.** A `Canvas` puts exact characters in exact colours anywhere. It can also hold shapes.

```python
import math

from ascicle import Canvas, Scene


def draw_radar(radar, scene):
    radar.clear()
    radar.write("RADAR", y=-35, colour="green")
    radar.write("@", x=20 * math.cos(scene.time), y=20 * math.sin(scene.time), colour=[51])


scene = Scene()
radar = Canvas(y=50)
radar.every_frame(draw_radar)
scene.add(radar)
scene.play()
```

**Make your own shape.** `Drawn` asks your function how bright each point is, from 0 to 1. Zero means nothing is there. `x` and `y` count from the shape's centre.

```python
import math

from ascicle import Drawn, Scene

scene = Scene()


def water(x, y):
    return 0.4 + 0.2 * math.sin(x / 5 + y / 3 + scene.time * 2)


scene.add(Drawn(water, y=75, width=300, height=50, colour="blue"))
scene.play()
```

- `still=True` is faster for a shape that never changes by itself.
- `light_from_upper_left(tilt_x, tilt_y)` shades your shape like the others. The tilts go from -1 to 1.

**Steer every particle yourself.** `particles.alive` is the list of living particles.

```python
from dataclasses import replace

from ascicle import Particles, Scene


def pull_to_the_middle(particles, scene):
    particles.alive = [replace(particle, x=particle.x * 0.95) for particle in particles.alive]


scene = Scene()
sparks = Particles(y=50, width=100, height=60)
sparks.every_frame(pull_to_the_middle)
scene.add(sparks)
scene.play()
```
