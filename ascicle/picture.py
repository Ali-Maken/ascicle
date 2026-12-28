from ascicle.colours import find_colours


def draw_picture(shapes, view):
    picture = {}
    for shape in shapes:
        picture |= draw_shape(shape, view)
    return picture


def draw_shape(shape, view):
    left = shape.x - shape.width / 2
    top = shape.y - shape.height / 2
    colours = find_colours(shape.colour)
    drawing = {}
    for row in view.rows_between(top, top + shape.height):
        for part, y in enumerate(heights_inside_row(row, view)):
            for column in view.columns_between(left, left + shape.width):
                light = shape.light_at(view.x_of(column) - shape.x, y - shape.y)
                if light:
                    drawing[row, column, part] = light, colours
    return drawing


def heights_inside_row(row, view):
    return view.y_of(row - 0.33), view.y_of(row), view.y_of(row + 0.33)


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
        if coloured and colours:
            colour = pick_by_light(colours, light)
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
