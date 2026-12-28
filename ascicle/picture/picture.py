from typing import NamedTuple

from ascicle.picture.drawing import Point, draw_thing
from ascicle.things.particles import Particles
from ascicle.things.thing import Place, find_visible_things


class Drawing(NamedTuple):
    settings: dict
    points: dict


def draw_changed_things(things, view, old_drawings):
    drawings = {}
    for thing, place in find_visible_things(things, Place()):
        drawing = old_drawings.get((thing, place))
        if has_changed(thing, drawing):
            drawing = Drawing(settings=vars(thing).copy(), points=draw_thing(thing, place, view))
        drawings[thing, place] = drawing
    return drawings


def has_changed(thing, old_drawing):
    is_new_here = old_drawing is None
    return is_new_here or not thing.still or vars(thing) != old_drawing.settings


def find_front_thing(drawings, view, x, y):
    row, column = view.row_of(y), view.column_of(x)
    for (thing, _), drawing in reversed(drawings.items()):
        is_solid = not isinstance(thing, Particles)
        is_here = any((row, column, part) in drawing.points for part in ("top", "middle", "bottom"))
        if is_solid and is_here:
            return thing
    return None


def stack_drawings(drawings):
    picture = {}
    for (thing, _), drawing in drawings.items():
        if isinstance(thing, Particles):
            picture |= keep_brighter_points(drawing.points, picture)
        else:
            picture |= drawing.points
    return picture


def keep_brighter_points(points, picture):
    nothing = Point(light=0, colours=None)
    brighter_points = {}
    for spot, point in points.items():
        is_brighter = point.light > picture.get(spot, nothing).light
        if is_brighter:
            brighter_points[spot] = point
    return brighter_points


def picture_to_text(picture, view, coloured):
    lines = []
    for row in range(view.rows):
        cells = [find_character_and_colour(picture, row, column) for column in range(view.columns)]
        lines.append(cells_to_text(cells, coloured))
    return "\n".join(lines)


def find_character_and_colour(picture, row, column):
    nothing = Point(light=0, colours=None)
    top = picture.get((row, column, "top"), nothing)
    middle = picture.get((row, column, "middle"), nothing)
    bottom = picture.get((row, column, "bottom"), nothing)
    average_light = (top.light + middle.light + bottom.light) / 3
    character = middle.character or pick_by_light(" .:-=+*#%@", average_light)
    return character, find_colour(top, middle, bottom)


def find_colour(top, middle, bottom):
    for point in (middle, top, bottom):
        if point.colours:
            return pick_by_light(point.colours, point.light)
    return None


def cells_to_text(cells, coloured):
    text = ""
    last_colour = None
    for character, colour in cells:
        is_new_colour = coloured and colour and colour != last_colour
        if is_new_colour:
            text += f"\033[38;5;{colour}m"
            last_colour = colour
        text += character
    return text


def pick_by_light(dark_to_bright, light):
    position = int(light * len(dark_to_bright))
    last_position = len(dark_to_bright) - 1
    return dark_to_bright[min(position, last_position)]
