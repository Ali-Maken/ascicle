import itertools
from functools import lru_cache
from typing import NamedTuple

from ascicle.picture.colours import add_light, pick_colour, red_green_blue
from ascicle.picture.drawing import draw_soft_part, draw_solid_part
from ascicle.picture.point import NOTHING, PARTS, Point
from ascicle.things.shapes import Shape
from ascicle.things.thing import Place, find_visible_things


class Drawing(NamedTuple):
    settings: dict
    solid: dict
    soft: dict


def draw_changed_things(things, view, old_drawings):
    drawings = {}
    for thing, place in find_visible_things(things, Place()):
        if isinstance(thing, Shape):
            thing.face_the_light()
        drawing = old_drawings.get((thing, place))
        if has_changed(thing, drawing):
            drawing = Drawing(
                settings=vars(thing).copy(),
                solid=draw_solid_part(thing, place, view),
                soft=draw_soft_part(thing, place, view),
            )
        drawings[thing, place] = drawing
    return drawings


def has_changed(thing, old_drawing):
    is_new_here = old_drawing is None
    return is_new_here or not thing.still or vars(thing) != old_drawing.settings


def find_front_thing(drawings, view, x, y):
    row, column = view.row_of(y), view.column_of(x)
    for (thing, _), drawing in reversed(drawings.items()):
        is_here = any((row, column, part) in drawing.solid for part in PARTS)
        if is_here:
            return thing
    return None


def stack_drawings(drawings, view):
    picture = view.empty_picture.copy()
    for drawing in drawings.values():
        picture |= shine_on(picture, drawing.soft)
        picture |= drawing.solid
    return picture


def shine_on(picture, soft_points):
    points_behind = map(picture.get, soft_points)
    return dict(zip(soft_points, map(shine_over, soft_points.values(), points_behind)))


@lru_cache(maxsize=100_000)
def shine_over(point, behind):
    if behind is NOTHING:
        return point

    light = max(point.light, behind.light, 0.01)
    mixed_colour = add_light(
        pick_colour(behind.colours, behind.light), round(behind.light / light, 2),
        pick_colour(point.colours, point.light), round(point.light / light, 2),
    )
    return Point(round(light, 4), (mixed_colour,), behind.character, behind.letters)


def picture_to_text(picture, view, coloured):
    cells = find_cells(picture)
    lines = [cells_to_text(line, coloured) for line in itertools.batched(cells, view.columns)]
    text = "\n".join(lines)
    return paint_night() + text if coloured else text


def paint_night():
    return "\033[48;2;4;5;10m"


def find_cells(picture):
    points = list(picture.values())
    return map(blend_into_cell, points[::3], points[1::3], points[2::3])


@lru_cache(maxsize=100_000)
def blend_into_cell(top, middle, bottom):
    average_light = (top.light + middle.light + bottom.light) / 3
    main_point = find_main_point(top, middle, bottom)
    character = middle.character or pick_letter(main_point.letters, average_light)
    return character, find_letter_colour(main_point)


def find_main_point(top, middle, bottom):
    for point in (middle, top, bottom):
        if point.colours:
            return point
    return NOTHING


def pick_letter(dark_to_bright, light):
    is_too_dark = light < 0.1
    if is_too_dark:
        return " "
    position = int((light * 10 - 1) * len(dark_to_bright) / 9)
    last_position = len(dark_to_bright) - 1
    return dark_to_bright[min(position, last_position)]


def find_letter_colour(point):
    if not point.colours:
        return None

    light = round(point.light, 2)
    colour = pick_colour(point.colours, light)
    is_exact_colour = point.character or light >= 0.75
    if is_exact_colour:
        return colour
    return dim(colour, 0.25 + light)


@lru_cache(maxsize=10_000)
def dim(colour, strength):
    strength = min(1, max(0, strength))
    return tuple(part * strength for part in red_green_blue(colour))


def cells_to_text(cells, coloured):
    if not coloured:
        return "".join(character for character, _ in cells)

    text = ""
    last_colour = None
    for character, colour in cells:
        is_new_colour = colour and colour != last_colour
        if is_new_colour:
            text += paint_letters(colour)
            last_colour = colour
        text += character
    return text


@lru_cache(maxsize=10_000)
def paint_letters(colour):
    is_blended = isinstance(colour, tuple)
    if is_blended:
        return "\033[38;2;{};{};{}m".format(*to_screen_numbers(colour))
    return f"\033[38;5;{colour}m"


def to_screen_numbers(colour):
    return [round(strength * 255) for strength in red_green_blue(colour)]
