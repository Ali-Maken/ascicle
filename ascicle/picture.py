import random

from ascicle.colours import find_colours
from ascicle.shapes import Backdrop


def draw_picture(things, view):
    back_to_front = sorted(things, key=lambda thing: thing.layer)
    picture = {}
    for thing in back_to_front:
        picture |= draw_thing(thing, view)
    return picture


def draw_thing(thing, view):
    if isinstance(thing, Backdrop):
        return draw_backdrop(thing, view)
    return draw_shape(thing, view)


def draw_backdrop(backdrop, view):
    top_colours = find_colours(backdrop.top)
    bottom_colours = find_colours(backdrop.bottom)
    same_every_time = random.Random(1)
    drawing = {}
    for row in range(view.rows):
        for column in range(view.columns):
            is_bottom_colour = same_every_time.random() < row / (view.rows - 1)
            colours = bottom_colours if is_bottom_colour else top_colours
            light = backdrop.brightness * same_every_time.uniform(0.7, 1)
            drawing |= {(row, column, part): (light, colours) for part in range(3)}
    return drawing


def draw_shape(shape, view):
    colours = find_colours(shape.colour)
    left, right = shape.x - shape.width / 2, shape.x + shape.width / 2
    top, bottom = shape.y - shape.height / 2, shape.y + shape.height / 2
    drawing = {}
    for point, x, y in view.points_inside(left, right, top, bottom):
        light = shape.light_at(x - shape.x, y - shape.y) * shape.brightness
        if light:
            drawing[point] = light, colours
    return drawing


def picture_to_text(picture, view, coloured):
    lines = []
    for row in range(view.rows):
        cells = [average_cell(picture, row, column) for column in range(view.columns)]
        lines.append(cells_to_text(cells, coloured))
    return "\n".join(lines)


def average_cell(picture, row, column):
    nothing = 0, None
    top_light, top_colours = picture.get((row, column, 0), nothing)
    middle_light, middle_colours = picture.get((row, column, 1), nothing)
    bottom_light, bottom_colours = picture.get((row, column, 2), nothing)
    light = (top_light + middle_light + bottom_light) / 3
    return light, middle_colours or top_colours or bottom_colours


def cells_to_text(cells, coloured):
    text = ""
    last_colour = None
    for light, colours in cells:
        colour = pick_by_light(colours, light) if coloured and colours else last_colour
        is_new_colour = colour != last_colour
        if is_new_colour:
            text += f"\033[38;5;{colour}m"
        last_colour = colour
        text += pick_by_light(" .:-=+*#%@", light)
    return text


def pick_by_light(dark_to_bright, light):
    position = int(light * len(dark_to_bright))
    last_position = len(dark_to_bright) - 1
    return dark_to_bright[min(position, last_position)]
