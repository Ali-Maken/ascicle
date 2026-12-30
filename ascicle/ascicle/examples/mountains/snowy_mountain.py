import random

from ascicle import Group, Scene
from ridges import add_with_reflection, find_point_between, make_rough_line

ROCK = {"colour": "haze", "brightness": 0.6, "outline": "pale haze", "letters": ";:/x%#", "grain": 0.8}
SHADED_ROCK = {**ROCK, "colour": ["midnight blue", "haze"], "brightness": 0.32, "outline": "haze"}
SNOW = {"letters": "%8#WM@", "grain": 0.4}
SHADED_SNOW = {"letters": "=xn%#&", "grain": 0.5}


def make_snowy_mountain(x, y, scale=1, layer=0):
    mountain = Group(x=x, y=y, scale=scale, layer=layer)
    left_side = make_rough_line([(-6, 54), (-20, 40), (-33, 35), (-54, 15), (-84, 0)])
    middle = make_rough_line([(-6, 54), (-1, 40), (-9, 27), (5, 12), (0, 0)])
    right_side = make_rough_line([(-6, 54), (10, 39), (24, 33), (42, 14), (74, 0)])
    add_with_reflection(mountain, left_side + middle[::-1], **ROCK)
    add_with_reflection(mountain, right_side + middle[::-1], **SHADED_ROCK)
    bright_snow = make_snow(left_side, middle)
    shaded_snow = make_snow(right_side, middle)
    add_with_reflection(mountain, bright_snow, colour=[189, 231], brightness=0.85, outline=[231], **SNOW)
    add_with_reflection(mountain, shaded_snow, colour="pale haze", brightness=0.65, outline=[146], **SHADED_SNOW)
    return mountain


def make_snow(side, middle):
    snowy_side = take_upper_part(side, share=0.65)
    snowy_middle = take_upper_part(middle, share=0.55)
    lower_edge = []
    steps = 12
    for step in range(1, steps):
        x, height = find_point_between(snowy_side[-1], snowy_middle[-1], step / steps)
        lower_edge.append((x, height - random.choice([0, 1, 2, 4, 9])))
    return snowy_side + lower_edge + snowy_middle[::-1]


def take_upper_part(line, share):
    return line[: int(len(line) * share)]


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_snowy_mountain(x=0, y=64))
    scene.play()
