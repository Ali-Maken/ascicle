from typing import NamedTuple

from ascicle.picture.colours import blend_colours, pick_by_light, seen_brightness
from ascicle.picture.drawing import Point, draw_soft_part, draw_solid_part, fill_cell
from ascicle.things.thing import Place, find_visible_things


class Drawing(NamedTuple):
    settings: dict
    solid: dict
    soft: dict


def draw_changed_things(things, view, old_drawings):
    drawings = {}
    for thing, place in find_visible_things(things, Place()):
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
        picture |= drawing.solid
    return picture


def lay_soft_part_over(soft_cells, picture):
    points = {}
    for (row, column), point in soft_cells.items():
        behind = picture.get((row, column, "middle"))
        points |= fill_cell(row, column, shine_over(point, behind) if behind else point)
    return points


def shine_over(point, behind):
    own_light, light_behind = seen_light(point), seen_light(behind)
    own_share = own_light / max(0.001, own_light + light_behind)
    colour = pick_by_light(point.colours, point.light)
    colour_behind = pick_by_light(behind.colours, behind.light)
    mixed_colour = blend_colours(colour_behind, colour, round(own_share, 1))
    return Point(max(point.light, behind.light), [mixed_colour], behind.character)


def seen_light(point):
    return point.light * seen_brightness(pick_by_light(point.colours, point.light))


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
