import itertools
import math

from ascicle.picture.point import NOTHING, PARTS
from ascicle.things.corners import find_edges


class View:
    def __init__(self, columns, rows, letter_shape=2):
        self.columns = columns
        self.rows = rows
        self.letter_shape = letter_shape
        self.rows_per_unit = min(rows, columns / letter_shape) / 100
        self.smallest_size = 0.75 / self.rows_per_unit
        self.empty_picture = dict.fromkeys(itertools.product(range(rows), range(columns), PARTS), NOTHING)

    def x_of(self, column):
        return (column + 0.5 - self.columns / 2) / self.rows_per_unit / self.letter_shape

    def y_of(self, row):
        return (row + 0.5 - self.rows / 2) / self.rows_per_unit + 50

    def column_of(self, x):
        return math.floor(self.columns / 2 + x * self.rows_per_unit * self.letter_shape)

    def row_of(self, y):
        return math.floor(self.rows / 2 + (y - 50) * self.rows_per_unit)

    def find_size_of(self, columns, rows):
        return columns / self.rows_per_unit / self.letter_shape, rows / self.rows_per_unit

    def has_cell(self, row, column):
        return 0 <= row < self.rows and 0 <= column < self.columns

    def columns_between(self, left, right):
        return range(max(0, self.column_of(left) - 1), min(self.columns, self.column_of(right) + 2))

    def columns_around(self, center, width):
        columns = self.columns_between(center.x - width / 2, center.x + width / 2)
        return [(column, self.x_of(column) - center.x) for column in columns]

    def columns_inside(self, left, right):
        return [column for column in self.columns_between(left, right) if left <= self.x_of(column) <= right]

    def rows_between(self, top, bottom):
        return range(max(0, self.row_of(top) - 1), min(self.rows, self.row_of(bottom) + 2))

    def cells_around(self, center, width, height):
        columns = self.columns_around(center, width)
        for row in self.rows_between(center.y - height / 2, center.y + height / 2):
            y = self.y_of(row) - center.y
            for column, x in columns:
                yield (row, column), x, y

    def points_around(self, center, width, height):
        columns = self.columns_around(center, width)
        for row, part, line_y in self.lines_between(center.y - height / 2, center.y + height / 2):
            y = line_y - center.y
            for column, x in columns:
                yield (row, column, part), x, y

    def lines_between(self, top, bottom):
        parts = [("top", -0.33), ("middle", 0), ("bottom", 0.33)]
        for row, (part, shift) in itertools.product(self.rows_between(top, bottom), parts):
            yield row, part, self.y_of(row + shift)

    def spots_in_box(self, center, width, height):
        left, right = center.x - width / 2, center.x + width / 2
        top, bottom = center.y - height / 2, center.y + height / 2
        columns = self.columns_inside(left, right)
        spots = []
        for row, part, y in self.lines_between(top, bottom):
            if top <= y <= bottom:
                spots += [(row, column, part) for column in columns]
        return spots

    def spots_in_polygon(self, polygon, center, width, height):
        own_width, own_height = polygon.find_size()
        spots = []
        for row, part, y in self.lines_between(center.y - height / 2, center.y + height / 2):
            edges = find_edges(tuple(polygon.points), (y - center.y) * own_height / height)
            for left_edge, right_edge in zip(edges[::2], edges[1::2]):
                left = center.x + left_edge * width / own_width
                right = center.x + right_edge * width / own_width
                spots += [(row, column, part) for column in self.columns_inside(left, right)]
        return spots
