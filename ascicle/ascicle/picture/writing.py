from ascicle.picture.colours import find_colours
from ascicle.picture.point import Point, fill_cell
from ascicle.things.mistakes import check_letter_width, check_sprite


def draw_text(text, place, view):
    words = str(text.text)
    check_letter_width(words)
    lines = words.split("\n")
    longest_line = max(len(line) for line in lines)
    first_row = view.row_of(place.y) - (len(lines) - 1) // 2
    first_column = view.column_of(place.x) - longest_line // 2
    point = Point(1, find_colours(text.colour))
    points = {}
    for row, line in enumerate(lines, start=first_row):
        points |= draw_line(line, row, first_column, point, view)
    return points


def draw_sprite(sprite, place, view):
    check_sprite(sprite.versions)
    height = sprite.height * place.scale * view.rows_per_unit
    is_gone = height <= 0
    if is_gone:
        return {}

    letters_across = view.letter_shape / 2
    lines = resize(find_best_version(sprite.versions, height), max(1, round(height)), letters_across)
    if place.flipped:
        lines = [mirror(line) for line in lines]
    first_row = view.row_of(place.y) - (len(lines) - 1) // 2
    first_column = view.column_of(place.x) - len(lines[0]) // 2
    colours = find_colours(sprite.colour)
    points = {}
    for number, line in enumerate(lines):
        light = 1 if sprite.flat else light_on_line(number, lines)
        point = Point(round(light * sprite.brightness, 4), colours)
        points |= draw_line(line, first_row + number, first_column, point, view)
    return points


def find_best_version(versions, height):
    drawings = [split_into_rows(version) for version in versions]
    return min(drawings, key=lambda rows: abs(len(rows) - height))


def split_into_rows(drawing):
    rows = drawing.removeprefix("\n").removesuffix("\n").split("\n")
    longest_row = max(len(row) for row in rows)
    return [row.ljust(longest_row) for row in rows]


def resize(rows, row_count, letters_across):
    growth = row_count / len(rows)
    column_count = max(1, round(len(rows[0]) * growth * letters_across))
    almost_fits = row_count == len(rows) and abs(column_count - len(rows[0])) <= len(rows[0]) / 10
    if almost_fits:
        return rows

    wanted_rows = [rows[int((number + 0.5) / growth)] for number in range(row_count)]
    wanted_columns = [int((number + 0.5) / column_count * len(rows[0])) for number in range(column_count)]
    return ["".join(row[column] for column in wanted_columns) for row in wanted_rows]


def mirror(line):
    turned_around = str.maketrans("/\\()<>[]{}dbYP", "\\/)(><][}{bdPY")
    return line[::-1].translate(turned_around)


def light_on_line(number, lines):
    drawn_lines = [position for position, line in enumerate(lines) if line.strip()]
    if len(drawn_lines) < 2:
        return 1
    way_down = (number - drawn_lines[0]) / (drawn_lines[-1] - drawn_lines[0])
    return 1 - 0.7 * min(1, max(0, way_down))


def draw_line(line, row, first_column, point, view):
    points = {}
    for column, character in enumerate(line, start=first_column):
        is_visible = character != " " and view.has_cell(row, column)
        if is_visible:
            points |= fill_cell(row, column, point._replace(character=character))
    return points
