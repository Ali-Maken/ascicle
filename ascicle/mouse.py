import re


class Mouse:
    def __init__(self):
        self.x = 0
        self.y = 50
        self.path = []

    def follow(self, spots):
        self.path = self.path[-1:] + spots
        if self.path:
            self.x, self.y = self.path[-1]


def find_mouse_spots(text, view):
    spots = []
    for column, row in re.findall(r"\033\[<\d+;(\d+);(\d+)", text):
        x = view.x_of(int(column) - 1)
        y = view.y_of(int(row) - 1)
        spots.append((x, y))
    return spots
