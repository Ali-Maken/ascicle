class View:
    def __init__(self, columns, rows):
        self.columns = columns
        self.rows = rows
        self.rows_per_unit = min(rows, columns / 2) / 100

    def x_of(self, column):
        return (column + 0.5 - self.columns / 2) / self.rows_per_unit / 2

    def y_of(self, row):
        return (row + 0.5 - self.rows / 2) / self.rows_per_unit + 50

    def column_of(self, x):
        return int(self.columns / 2 + x * self.rows_per_unit * 2)

    def row_of(self, y):
        return int(self.rows / 2 + (y - 50) * self.rows_per_unit)

    def columns_between(self, left, right):
        return range(max(0, self.column_of(left) - 1), min(self.columns, self.column_of(right) + 2))

    def rows_between(self, top, bottom):
        return range(max(0, self.row_of(top) - 1), min(self.rows, self.row_of(bottom) + 2))

    def points_inside(self, left, right, top, bottom):
        columns = self.columns_between(left, right)
        for row in self.rows_between(top, bottom):
            for part in range(3):
                y = self.y_of(row + (part - 1) * 0.33)
                for column in columns:
                    yield (row, column, part), self.x_of(column), y
