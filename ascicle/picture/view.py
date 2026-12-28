import itertools
import math


class View:
    def __init__(self, columns, rows):
        self.columns = columns
        self.rows = rows
        self.rows_per_unit = min(rows, columns / 2) / 100
        self.smallest_size = 0.75 / self.rows_per_unit

    def x_of(self, column):
        return (column + 0.5 - self.columns / 2) / self.rows_per_unit / 2

    def y_of(self, row):
        return (row + 0.5 - self.rows / 2) / self.rows_per_unit + 50

    def column_of(self, x):
        return math.floor(self.columns / 2 + x * self.rows_per_unit * 2)

    def row_of(self, y):
        return math.floor(self.rows / 2 + (y - 50) * self.rows_per_unit)

    def columns_between(self, left, right):
        return range(max(0, self.column_of(left) - 1), min(self.columns, self.column_of(right) + 2))

    def rows_between(self, top, bottom):
        return range(max(0, self.row_of(top) - 1), min(self.rows, self.row_of(bottom) + 2))

    def cells_around(self, center, width, height):
        columns = self.columns_between(center.x - width / 2, center.x + width / 2)
        for row in self.rows_between(center.y - height / 2, center.y + height / 2):
            y = self.y_of(row) - center.y
            for column in columns:
                yield (row, column), self.x_of(column) - center.x, y

    def points_around(self, center, width, height):
        columns = self.columns_between(center.x - width / 2, center.x + width / 2)
        rows = self.rows_between(center.y - height / 2, center.y + height / 2)
        parts = [("top", -0.33), ("middle", 0), ("bottom", 0.33)]
        for row, (part, shift) in itertools.product(rows, parts):
            y = self.y_of(row + shift) - center.y
            for column in columns:
                yield (row, column, part), self.x_of(column) - center.x, y
