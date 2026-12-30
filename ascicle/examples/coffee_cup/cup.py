import math

from ascicle import Drawn, Group, Ring, Scene, light_from_upper_left


def make_cup():
    cup = Group(y=50, scale=0.8)
    cup.add(Drawn(saucer_light, y=37, width=120, height=28, colour="cream", still=True))
    cup.add(Ring(x=39, y=17, width=36, height=36, thickness=9, colour="cream"))
    cup.add(Drawn(body_light, y=22.5, width=74, height=45, colour="cream", still=True))
    cup.add(Drawn(rim_light, width=74, height=21, colour="cream", still=True))
    cup.add(Drawn(coffee_light, width=60, height=16, colour="brown", still=True))
    return cup


def saucer_light(x, y):
    distance = math.hypot(x / 60, y / 14)
    is_outside = distance >= 1
    if is_outside:
        return 0
    return 0.4 + 0.25 * distance**4 - x / 300


def body_light(x, y):
    depth = y / 45 + 0.5
    is_above_or_below = depth <= 0 or depth >= 1
    if is_above_or_below:
        return 0

    half_width = 37 * math.sqrt(1 - depth**3)
    is_beside = abs(x) >= half_width
    if is_beside:
        return 0

    return light_from_upper_left(x / half_width, depth**3)


def rim_light(x, y):
    is_outside = math.hypot(x / 37, y / 10.5) >= 1
    if is_outside:
        return 0
    return 0.88 - x / 300


def coffee_light(x, y):
    is_outside = math.hypot(x / 30, y / 8) >= 1
    if is_outside:
        return 0
    return 0.2


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_cup())
    scene.play()
