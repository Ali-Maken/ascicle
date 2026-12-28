from functools import lru_cache
from typing import NamedTuple

from ascicle.picture.colours import add_light, pick_by_light, pick_colour, red_green_blue
from ascicle.picture.drawing import Point, draw_soft_part, draw_solid_part, fill_cell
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
        is_here = any((row, column, part) in drawing.solid for part in ("top", "middle", "bottom"))
        if is_here:
            return thing
    return None


def stack_drawings(drawings):
    picture = {}
    for drawing in drawings.values():
        picture |= lay_soft_part_over(drawing.soft, picture)
        picture |= keep_what_is_behind_letters(drawing.solid, picture)
    return picture


def keep_what_is_behind_letters(points, picture):
    has_letters = any(point.character for point in points.values())
    if not has_letters:
        return points
    return {spot: point._replace(behind=picture.get(spot)) for spot, point in points.items()}


def lay_soft_part_over(soft_cells, picture):
    points = {}
    for (row, column), point in soft_cells.items():
        for spot in fill_cell(row, column, point):
            points[spot] = shine_over(point, picture.get(spot))
    return points


def shine_over(point, behind):
    if behind is None:
        return point

    light = max(point.light, behind.light, 0.01)
    mixed_colour = add_light(
        pick_colour(behind.colours, behind.light), round(behind.light / light, 2),
        pick_colour(point.colours, point.light), round(point.light / light, 2),
    )
    is_letter = behind.character is not None
    behind_letter = shine_over(point, behind.behind) if is_letter else None
    return Point(round(light, 4), (mixed_colour,), behind.character, behind_letter)


def picture_to_text(picture, view, coloured):
    lines = []
    for row in range(view.rows):
        cells = [find_cell(picture, row, column) for column in range(view.columns)]
        lines.append(cells_to_text(cells, coloured))
    return "\n".join(lines)


def find_cell(picture, row, column):
    nothing = Point(light=0, colours=None)
    return blend_into_cell(
        picture.get((row, column, "top"), nothing),
        picture.get((row, column, "middle"), nothing),
        picture.get((row, column, "bottom"), nothing),
    )


@lru_cache(maxsize=20_000)
def blend_into_cell(top, middle, bottom):
    average_light = (top.light + middle.light + bottom.light) / 3
    character = middle.character or pick_by_light(" .:-=+*#%@", average_light)
    return character, find_colour(top, middle, bottom), find_colour_behind(top, middle, bottom)


def find_colour(top, middle, bottom):
    for point in (middle, top, bottom):
        if point.colours:
            return pick_colour(point.colours, round(point.light, 2))
    return None


def find_colour_behind(top, middle, bottom):
    is_same_all_over = top is middle is bottom
    if is_same_all_over:
        return find_shade(middle)

    shades = [find_shade(point) for point in (top, middle, bottom)]
    return tuple(sum(strengths) / 3 for strengths in zip(*shades))


def find_shade(point):
    is_empty = point is None or not point.colours
    if is_empty:
        return 0, 0, 0
    if point.character:
        return find_shade(point.behind)
    light = round(point.light, 2)
    return darken(pick_colour(point.colours, light), light)


@lru_cache(maxsize=10_000)
def darken(colour, light):
    return tuple(strength * 0.5 * min(1, light) for strength in red_green_blue(colour))


def cells_to_text(cells, coloured):
    if not coloured:
        return "".join(character for character, _, _ in cells)

    text = ""
    last_colour = last_colour_behind = None
    for character, colour, colour_behind in cells:
        if colour_behind != last_colour_behind:
            text += paint_behind(colour_behind)
            last_colour_behind = colour_behind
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


@lru_cache(maxsize=10_000)
def paint_behind(colour):
    return "\033[48;2;{};{};{}m".format(*to_screen_numbers(colour))


def to_screen_numbers(colour):
    return [round(strength * 255) for strength in red_green_blue(colour)]
