import os
import re
from unittest import mock

from ascicle import Scene
from ascicle.picture.colours import red_green_blue


def make_scene(columns=80, rows=24):
    with mock.patch.dict(os.environ, {"COLUMNS": str(columns), "LINES": str(rows)}):
        return Scene()


def print_things(*things, columns=80, rows=24):
    scene = make_scene(columns, rows)
    for thing in things:
        scene.add(thing)
    return scene.to_text()


def read_letter_colours(text):
    return [read_colour(code) for code in re.findall(r"\033\[38;([\d;]+)m", text)]


def read_colours_behind(text):
    return [read_colour(code) for code in re.findall(r"\033\[48;([\d;]+)m", text)]


def read_colour(code):
    numbers = [int(number) for number in code.split(";")]
    is_terminal_number = numbers[0] == 5
    if is_terminal_number:
        return red_green_blue(numbers[1])
    return tuple(strength / 255 for strength in numbers[1:])


def is_reddish(colour):
    red, green, blue = colour
    return red > 0.3 and red > 2 * green and red > 2 * blue
