# Learn ascicle

**Everything is a thing. Every thing has a place and a size.** What you can do to a ball, you can do to a train and to a whole scene.

Start every scene file with `from ascicle import Scene, Ball, ...`: the names of the things you use. Then make a scene with `scene = Scene()`, add your things to it, and end with `scene.play()`.

Save it as `my_scene.py` and play it with `python my_scene.py`. Ctrl+C stops it. `python my_scene.py --frame 30` prints one still picture.

## Six rules

1. Every thing has a place and a size.
2. You say where, and the thing works out the numbers.
3. Without `seconds` it happens at once. With `seconds` it goes there slowly. `forever=True` repeats that step without end.
4. Things in a group move together.
5. What you add last is in front. Only an `orbit` passes in front and behind by itself, and the sky is always behind.
6. If something cannot be done, it tells you in one sentence.

## Things

| Thing | What it is | Made with |
|---|---|---|
| `Scene` | The whole picture | `Scene()`, then `scene.add(...)`, and `scene.play()` at the end |
| `Group` | Several things that are one thing | `Group()`, then `group.add(...)` |
| `Ball`, `Box` | A round or square shape | `width`, `height` |
| `Ring` | A round shape with a hole | `width`, `height`, `thickness` |
| `Polygon` | Any shape with corners | a list of corners: `[(x, y), ...]` |
| `Sprite` | A drawing made of typed letters | the drawing, `height` |
| `Text` | Words | the words |
| `Particles` | Smoke, snow, sparks | `width`, `height`, `per_second`, `lifetime`, `speed_x`, `speed_y`, `size` |
| `Backdrop` | The sky, from top to bottom | `top`, `middle`, `bottom`: colours |
| `Stars` | A night sky full of stars | `count` |

**Place.** Every thing takes `x` and `y`, except the scene and the sky, which fill the window. `x=0` is the middle of the window, `y=0` the top and `y=100` the bottom. A step sideways is as long as a step down, so a wide window reaches from about -85 to 85. `width` and `height` use the same steps. Inside a group, `x` and `y` count from the group's own place, so `y=-10` is above it.

A thing's place is its middle. For a `Group` and a `Polygon`, it is the point `(0, 0)` that you count the parts or corners from. It turns and grows around that point, so give something that stands on the ground its `(0, 0)` at the foot.

**Look.** Shapes also take `colour`, `brightness` (0 to 1), `flat=True` for even light, `glow` for lamps (10 to 30 shines well), and `letters` with `grain` for rough things.

**Light.** Light comes from the upper left. `planet.lit_by = sun` lights a shape from another thing instead, wherever that thing goes. When one of them circles the other with `orbit`, the light also comes from the front and from behind: with the sun behind it, a planet is dark with a faint edge. Give the sun a `glow`, so that it looks like a lamp. Each shape needs its own `lit_by`, also inside a group. Shapes with `flat=True` or `glow` ignore it, and nothing throws a shadow on anything else.

**Colours.** black, grey, white, cream, brown, red, orange, yellow, green, teal, blue, navy, purple, pink, haze, moonlight, fire, ocean, and some darker ones such as "dark green" and "midnight blue". `ascicle colours` shows them all.

## Tools

They work on every thing. Left, right, up and down always mean what you see on the screen.

| Tool | What it does |
|---|---|
| `thing.move_to(x=40, y=60)` | Goes to a place |
| `thing.move_to(other)` | Goes to the place of another thing |
| `thing.shift(right=10, down=5)` | Goes a bit further. A minus goes left or up |
| `thing.next_to(other, side="right", gap=2)` | Sits beside another thing: right, left, above or below. To the right or left, it keeps its height |
| `thing.stand_on(ground)` | Puts its foot on another thing, straight above or below where it is. `at="middle"` is for a road or a field, where it stands in the middle |
| `thing.rotate(45)` | Turns clockwise around its own place, in degrees |
| `thing.scale_to(2)` | Gets twice its normal size. `1` is normal, `0` hides it |
| `thing.edges` | Its `left`, `right`, `top` and `bottom` on the screen |

All but `edges` take `seconds`. `shift` and `rotate` also take `forever=True`: `rotate(360, seconds=10, forever=True)` goes round once every 10 seconds.

Two movements never end by themselves:

| Tool | What it does |
|---|---|
| `thing.slide(speed=-10)` | Slides sideways for ever and comes back on the other side |
| `thing.orbit(around=sun, width=100, height=30, seconds=20, start=0.5)` | Circles another thing, and looks smaller at the back. `start` is how far round it begins, from 0 to 1 |

- **Add first, then place.** Put both things in their group or scene before you place one beside the other.
- **The newest wins.** Movements do not wait for each other. A new one takes the place of an old one that moves the same way, and goes on from where it is. So a short `rotate` also ends one that was `forever`.

For anything else, `thing.every_frame(function)` runs `function(thing, scene)` about 15 times a second. `scene.wave(seconds=4)` goes smoothly from -1 to 1 and back. That is how things sway: inside such a function, `thing.angle = 20 * scene.wave(seconds=4)` swings it 20 degrees each way.

## Make your own things

Put a few things in a group, and you have a new thing. This function makes a lamp:

```python
def make_lamp(x, y):
    lamp = Group(x=x, y=y)
    lamp.add(Box(width=2, height=30, colour="grey"))
    lamp.add(Ball(y=-18, width=8, height=8, colour="yellow", glow=20))
    lamp.on_click(spin)
    return lamp


def spin(lamp, scene):
    lamp.rotate(360, seconds=2)
```

Now use it like any other thing, as often as you like:

```python
left = make_lamp(x=-40, y=60)
right = make_lamp(x=40, y=60)
scene.add(left, right)
right.scale_to(1.5, seconds=3)
```

- **Every tool works on it**, because your lamp is a thing too.
- **`on_click(spin)`** runs `spin(lamp, scene)` when someone clicks the lamp. Give the name without brackets.
- **A group has no colour of its own.** Each of its parts has one.
- **A group can hold other groups.** The sails of a windmill can be a group that turns by itself and has its own `on_click`. A click on the sails also counts as a click on the windmill.

The guide shows how to [keep a thing in its own file](docs/GUIDE.md#build-from-parts-like-lego), and how to [draw a shape](docs/GUIDE.md#go-deeper) that balls and boxes cannot make.

## What a terminal cannot do

- Typed letters always stay upright, so a `Sprite`, a `Text` and any group that holds one cannot rotate.
- `Text` is always one letter high. In a group that grows, the words move but keep their size.
- A `Backdrop` always runs from the top of the window to the bottom, also in a scene that turns. It looks the same from left to right, so you cannot see it move sideways.

[The guide](docs/GUIDE.md) has everything else: colours, the mouse, clicks, parts and recipes.
