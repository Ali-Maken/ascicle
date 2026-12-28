class View:
    def __init__(self, columns, rows):
        self.columns = columns
        self.rows = rows
        self.rows_per_unit = min(rows, columns / 2) / 100

    def x_of(self, column):
        return (column + 0.5 - self.columns / 2) / self.rows_per_unit / 2

    def y_of(self, row):
        return (row + 0.5 - self.rows / 2) / self.rows_per_unit + 50

    def columns_between(self, left, right):
        first = self.columns / 2 + left * self.rows_per_unit * 2
        last = self.columns / 2 + right * self.rows_per_unit * 2
        return range(max(0, int(first) - 1), min(self.columns, int(last) + 2))

    def rows_between(self, top, bottom):
        first = self.rows / 2 + (top - 50) * self.rows_per_unit
        last = self.rows / 2 + (bottom - 50) * self.rows_per_unit
        return range(max(0, int(first) - 1), min(self.rows, int(last) + 2))
