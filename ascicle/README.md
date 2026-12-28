# Ascicle

Make moving ASCII scenes in the terminal.

Install it once, from this folder. After that it works from anywhere:

```
python -m pip install -e .
```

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
- `x` and `y` are always the centre of a thing.
- A higher `layer` is in front. On the same layer, the thing added last is in front.
- Whatever you leave empty stays black.

## Shapes

| Shape | Made with |
|---|---|
| `Backdrop` | `top`, `bottom` and, if you like, `middle`: colours that melt into each other |
| `Stars` | `count`; they twinkle by themselves |
| `Ball`, `Box` | `width`, `height` |
| `Ring` | `width`, `height`, `thickness` (at least 2 looks best) |
| `Polygon` | corner points around its own centre: `Polygon([(-20, 10), (0, -15), (20, 10)], y=50)` |
| `Text` | the words: `Text("OPEN", y=20)`. Write downwards with `"O\nP\nE\nN"`. Letters are always one character big, and spaces are see-through. Change the words with `sign.text = "CLOSED"`. Text stays readable in a flipped group, so turn a small fish yourself: `fish.text = "<><"` |

`Ball`, `Box`, `Ring`, `Polygon` and `Drawn` share these settings:

| Setting | Meaning |
|---|---|
| `x`, `y`, `layer`, `scale` | Where it is and how big |
| `colour` | A name or a list of numbers, see below |
| `brightness` | 0 to 1. At 0 it is solid black, not invisible |
| `flat` | `True` gives even light, for walls, windows and signs. Otherwise it looks round |
| `glow` | How far light spreads around it and onto what is behind, for suns, lamps and headlights. Try 10 to 30 |
| `grain` | How rough it looks, 0 to 1, for rock, trees and planets |
| `lit_by` | The thing that lights it: `lit_by=sun`. Otherwise light comes from the upper left |

`Backdrop` also takes `brightness` (0.35 if you leave it out) and `layer`. `Stars` and `Text` also take `colour` and `layer`.

## Colour and brightness

See every colour with `python -m ascicle`:

- black, grey, white, cream, brown, red, orange, yellow, green, teal, blue, navy, purple, pink
- dark grey, dark brown, dark red, dark green, dark teal, dark blue, for night and shadows
- midnight blue, midnight teal, midnight red, midnight purple, midnight grey, which stay dark however bright the light, for walls and roads at night
- haze, for things far away
- moonlight, for a moon with `glow=40` that shines softly into a dark sky
- fire and ocean, which change colour from dark to bright

Light decides three things at once: the character, from `.` through `:-=+*#%` to `@`, the shade of its colour, and a darker shade that fills the space behind it. That is why a scene looks like a photo from afar.

A named colour or a list changes smoothly from dark to bright. Your terminal must show millions of colours, as Ghostty, iTerm2, Kitty and VS Code do.

For exact colours, give a list of terminal numbers from dark to bright: `colour=[52, 124, 203]`.

## Move things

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
- `slide(house, speed=-10)` slides for ever and comes back on the other side. Place a row from -150 to 150 to fill any window. For a few things that should come back sooner, `loop=220` is just wider than most windows. Change `house.speed` whenever you like.
- `scene.pace = 0.5` halves the speed of particles and of everything that slides or orbits, and 0 stops it.
- `scene.wave(seconds=4)` goes smoothly from -1 to 1 and back, for ever. Use it for anything that sways, floats or breathes: `boat.y = 50 + 2 * scene.wave(seconds=4)`. `delay=1` lags a second behind, so a plant bends from the bottom up.
- `scene.wrap_around(ball, margin=10)` brings a thing back on the other side once it has left the screen, sideways or up and down.
- `orbit(earth, around=sun, width=100, height=30, seconds=20)` circles another thing, passing in front and behind. `start=0` begins on the right, `0.25` in front, `0.5` on the left and `0.75` behind. Negative `seconds` circles the other way.
- `slide` and `orbit` are ready-made movements: `from ascicle import orbit, slide`. Make your own the same way, with `every_frame`.
- `scene.add(sun, earth, moon)` adds several things at once. `scene.remove(ball)` takes one away.
- A thing can carry your own numbers: write `ball.speed = 20`, then use `ball.speed` in your function.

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

`(5, 8)` means each particle picks its own value between 5 and 8.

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
| `scene.mouse.x`, `scene.mouse.y` | Where the mouse is. Until it first moves, that is the middle of the screen |
| `scene.mouse.is_down` | A button is held |

## Recipes

**A building with lit windows**

```python
import random

from ascicle import Backdrop, Box, Group, Scene, Text


def make_building(x, height):
    building = Group(x=x, y=100 - height / 2)
    building.add(Box(width=24, height=height, colour="midnight blue", flat=True))
    for window_x in range(-9, 10, 3):
        for window_y in range(5, height, 6):
            building.add(make_window(window_x, window_y - height / 2))
    return building


def make_window(x, y):
    return Text("▪", x=x, y=y, colour=random.choice(["yellow", "cream", "midnight blue"]))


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
from ascicle import Backdrop, Box, Scene, slide


def add_row(scene, speed, height, colour):
    for x in range(-150, 150, 30):
        house = Box(x=x, y=100 - height / 2, width=22, height=height, colour=colour, flat=True, brightness=0.8)
        slide(house, speed)
        scene.add(house)


scene = Scene()
scene.add(Backdrop(top="navy", middle="purple", bottom="pink", brightness=0.7))
add_row(scene, speed=-3, height=70, colour="haze")
add_row(scene, speed=-7, height=45, colour="midnight teal")
add_row(scene, speed=-14, height=20, colour="midnight blue")
scene.play()
```

Far rows move slowly and near rows quickly, which makes a flat picture look deep. See the `city` folder beside this one for a whole city.

**Something that shies away from the mouse**

```python
from ascicle import Backdrop, Scene, Text


def swim_away(fish, scene):
    is_scared = scene.mouse.is_near(fish, distance=20)
    if is_scared:
        away = 1 if fish.x > scene.mouse.x else -1
        fish.x += 30 * away * scene.seconds
        fish.text = "><>" if away == 1 else "<><"


scene = Scene()
scene.add(Backdrop(top="teal", bottom="midnight blue"))
for x in range(-60, 61, 20):
    fish = Text("><>", x=x, y=50, colour="orange")
    fish.every_frame(swim_away)
    scene.add(fish)
scene.play()
```

See the `aquarium` folder for a whole school, and `mountains` for a lake that ripples.

**A planet lit by its sun**

```python
from ascicle import Ball, Scene, Stars, orbit

scene = Scene()
sun = Ball(y=50, width=30, height=30, colour="fire", glow=20)
earth = Ball(width=14, height=14, colour="blue", grain=0.5, lit_by=sun)
orbit(earth, around=sun, width=110, height=40, seconds=20)
moon = Ball(width=4, height=4, lit_by=sun)
orbit(moon, around=earth, width=24, height=10, seconds=5)
scene.add(Stars(), sun, earth, moon)
scene.play()
```

A ring such as Saturn's is many small balls, each with its own `start`. See `solar_system/planets.py` beside this folder.

**Keep it fast.** Things that stand still cost almost nothing. Big moving things cost the most, above all with `glow` or `Drawn`. A `Box` or `Polygon` with `flat=True` is the cheapest.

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
