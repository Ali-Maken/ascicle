def draw_picture(shapes, view):
    picture = {}
    for shape in shapes:
        picture |= draw_shape(shape, view)
    return picture


def draw_shape(shape, view):
    left = shape.x - shape.width / 2
    top = shape.y - shape.height / 2
    lights = {}
    for row in view.rows_between(top, top + shape.height):
        for part, y in enumerate(heights_inside_row(row, view)):
            for column in view.columns_between(left, left + shape.width):
                light = shape.light_at(view.x_of(column) - shape.x, y - shape.y)
                if light:
                    lights[row, column, part] = light
    return lights


def heights_inside_row(row, view):
    return view.y_of(row - 0.33), view.y_of(row), view.y_of(row + 0.33)


def picture_to_text(picture, view):
    lines = []
    for row in range(view.rows):
        characters = [cell_to_character(picture, row, column) for column in range(view.columns)]
        lines.append("".join(characters))
    return "\n".join(lines)


def cell_to_character(picture, row, column):
    light = sum(picture.get((row, column, part), 0) for part in range(3)) / 3
    return pick_by_light(" .:-=+*#%@", light)


def pick_by_light(dark_to_bright, light):
    position = int(light * len(dark_to_bright))
    last_position = len(dark_to_bright) - 1
    return dark_to_bright[min(position, last_position)]
