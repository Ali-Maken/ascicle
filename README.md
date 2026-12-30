# ascicle

**Moving scenes made of letters, in your terminal.**

Everything is a thing: a ball, a lamp, a whole train. Use ours, or make your own.

![A solar system made of letters: planets lit by the sun, in front of the Milky Way](docs/pictures/solar_system.png)

## Look around

```
python -m pip install git+https://github.com/Ali-Maken/ascicle
ascicle examples
```

Pick a scene with the arrow keys and press Enter. Ctrl+C brings you back to the menu.

**Zoom out first** (Cmd or Ctrl and `-`): smaller letters, sharper picture.

You need Python 3.14 on macOS or Linux, and a terminal with millions of colours, such as Ghostty, iTerm2, Kitty or VS Code. Nothing else gets installed.

## Make your own

```python
from ascicle import Ball, Scene, Stars

scene = Scene()
planet = Ball(y=50, width=40, height=40, colour="orange")
moon = Ball(width=10, height=10, colour="moonlight", glow=15)
planet.lit_by = moon
scene.add(Stars(), planet, moon)
moon.orbit(around=planet, width=110, height=30, seconds=12)
scene.play()
```

Save it as `my_scene.py` and run `python my_scene.py`. The moon circles the planet and lights it from every side.

There is one idea to learn: **everything is a thing with a place and a size.** What you can do to a ball, you can do to a train.

- [LEARN.md](LEARN.md) teaches it on one page.
- [Make your own things](LEARN.md#make-your-own-things), such as a lamp, and use them like ours.
- [The guide](docs/GUIDE.md) has the details: colours, smoke, clicks, the mouse and recipes.

## The examples

They are just for fun. Move the mouse and click around.

| | |
|---|---|
| ![City](docs/pictures/city.png) `ascicle examples city` | ![Mountains](docs/pictures/mountains.png) `ascicle examples mountains` |
| ![Train](docs/pictures/train.png) `ascicle examples train` | ![Autumn](docs/pictures/autumn.png) `ascicle examples autumn` |
| ![Aquarium](docs/pictures/aquarium.png) `ascicle examples aquarium` | ![Coffee cup](docs/pictures/coffee_cup.png) `ascicle examples coffee_cup` |

## Look inside

[How it is built and why](docs/SPEC.md), and [what each step taught us](docs/LOG.md).

MIT licence: use it as you like, and keep the name in it.
