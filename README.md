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
- `scene.left`, `scene.right`, `scene.top` and `scene.bottom` are the real edges of your window.
- `x` and `y` are always the centre of a thing.
- A higher `layer` is in front.

## Shapes

| Shape | Made with |
|---|---|
| `Backdrop` | `top`, `bottom`: two colours |
| `Ball`, `Box` | `width`, `height` |
| `Ring` | `width`, `height`, `thickness` |
| `Polygon` | corner points around its own centre: `Polygon([(-20, 10), (0, -15), (20, 10)], y=50)` |
| `Text` | the words, such as `Text("OPEN", y=20)` |

All but `Backdrop` take `x`, `y`, `colour` and `layer`. All but `Text` take `brightness` from 0 to 1.

`Ball`, `Box`, `Ring`, `Polygon` and `Drawn` also take:

- `glow`: how far light spreads around it, for suns, lamps and headlights. Try 10 to 30.
- `grain`: how rough it looks, from 0 to 1, for rock, trees and planets.

Colours: black, grey, white, cream, brown, red, orange, yellow, green, teal, blue, navy, purple, pink.
For an exact colour, give its terminal number in a list: `colour=[226]`. Several numbers go from dark to bright.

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

`scene.seconds` is the time since the last frame. `scene.time` is the time since the start.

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

Inside a group, `x` and `y` count from the group's centre. `flipped=True` turns it to face the other way.

## Particles

```python
from ascicle import Backdrop, Particles, Scene

scene = Scene()
scene.add(Backdrop())
scene.add(Particles(width=200, speed_y=(12, 18), lifetime=(5, 8), sway=3, size=2, colour="white"))
scene.play()
```

| Setting | Meaning |
|---|---|
| `width`, `height` | Area where they are born |
| `per_second` | How many are born |
| `lifetime` | Seconds each one lives; they fade as they age |
| `speed_x`, `speed_y` | Units per second. Negative `speed_y` rises |
| `gravity`, `sway` | Pull downwards, drift from side to side |
| `size`, `growth` | Starting size, and change per second |
| `thickness` | 0.2 is thin like steam, 1 is normal, 3 is solid |
| `pushed_by_mouse` | `True` lets the mouse blow them around |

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
| `thing.on_click(function)` | Runs `function(thing, scene)` when the thing, or any part of a group, is clicked |
| `scene.mouse.is_over(thing)` | The thing is under the mouse, with nothing in front |
| `scene.mouse.is_near(thing, distance=20)` | The mouse is within 20 units of its centre |
| `scene.mouse.x`, `scene.mouse.y` | Where the mouse is |
| `scene.mouse.is_down` | A button is held |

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
