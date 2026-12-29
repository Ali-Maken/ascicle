from ascicle.picture.colours import find_colours
from ascicle.picture.point import Point, fill_cell


def draw_outline(shape, points, view):
    cells = {(row, column) for row, column, _ in points}
    colours = find_colours(shape.outline)
    outline = {}
    for row, column in cells:
        edge = pick_edge(row, column, cells, view)
        if edge:
            outline |= fill_cell(row, column, Point(1, colours, edge))
    return outline


def pick_edge(row, column, cells, view):
    ends_above = ends_at(row - 1, column, cells, view)
    ends_below = ends_at(row + 1, column, cells, view)
    ends_left = ends_at(row, column - 1, cells, view)
    ends_right = ends_at(row, column + 1, cells, view)
    is_rising = (row - 1, column + 1) in cells or (row + 1, column - 1) in cells
    is_falling = (row - 1, column - 1) in cells or (row + 1, column + 1) in cells

    if is_rising and (ends_above and ends_left or ends_below and ends_right):
        return "/"
    if is_falling and (ends_above and ends_right or ends_below and ends_left):
        return "\\"
    if ends_above:
        return "_"
    if ends_left or ends_right:
        return "|"
    return "_" if ends_below else None


def ends_at(row, column, cells, view):
    return (row, column) not in cells and view.has_cell(row, column)
