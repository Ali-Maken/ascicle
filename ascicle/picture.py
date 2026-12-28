import random

from ascicle.colours import find_colours
from ascicle.shapes import Backdrop
from ascicle.things import Place, find_visible_things


def draw_changed_things(things, view, old_drawings):
    drawings = {}
    for thing, place in find_visible_things(things, Place()):
        settings = vars(thing).copy()
        old_settings, old_drawing = old_drawings.get((thing, place), (None, None))
        is_unchanged = settings == old_settings
        drawing = old_drawing if is_unchanged else draw_thing(thing, place, view)
        drawings[thing, place] = settings, drawing
    return drawings


def stack_drawings(drawings):
    picture = {}
    for _, drawing in drawings.values():
        picture |= drawing
    return picture


def draw_thing(thing, place, view):
    if isinstance(thing, Backdrop):
        return draw_backdrop(thing, view)
    return draw_shape(thing, place, view)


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


def draw_shape(shape, place, view):
    colours = find_colours(shape.colour)
    half_width = shape.width / 2 * place.scale
    half_height = shape.height / 2 * place.scale
    points = view.points_inside(
        left=place.x - half_width,
        right=place.x + half_width,
        top=place.y - half_height,
        bottom=place.y + half_height,
    )
    drawing = {}
    for point, x, y in points:
        light = shape.light_at((x - place.x) / place.scale, (y - place.y) / place.scale) * shape.brightness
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
    top = picture.get((row, column, 0), nothing)
    middle = picture.get((row, column, 1), nothing)
    bottom = picture.get((row, column, 2), nothing)
    average_light = (top[0] + middle[0] + bottom[0]) / 3
    return average_light, find_cell_colour(top, middle, bottom)


def find_cell_colour(top, middle, bottom):
    for light, colours in (middle, top, bottom):
        if colours:
            return pick_by_light(colours, light)
    return None


def cells_to_text(cells, coloured):
    text = ""
    last_colour = None
    for light, colour in cells:
        is_new_colour = coloured and colour and colour != last_colour
        if is_new_colour:
            text += f"\033[38;5;{colour}m"
            last_colour = colour
        text += pick_by_light(" .:-=+*#%@", light)
    return text


def pick_by_light(dark_to_bright, light):
    position = int(light * len(dark_to_bright))
    last_position = len(dark_to_bright) - 1
    return dark_to_bright[min(position, last_position)]
