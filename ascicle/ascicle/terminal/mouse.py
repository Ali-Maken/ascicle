import math
import re

from ascicle.things.thing import find_place


class Mouse:
    def __init__(self):
        self.x = 0
        self.y = 50
        self.path = []
        self.clicks = []
        self.is_down = False
        self.has_moved = False
        self.things_under = []
        self.unfinished_signal = ""

    def read(self, text, view):
        text = self.unfinished_signal + text
        self.unfinished_signal = find_unfinished_signal(text)
        spots = []
        for button, column, row, ending in re.findall(r"\033\[<(\d+);(\d+);(\d+)([Mm])", text):
            spot = view.x_of(int(column) - 1), view.y_of(int(row) - 1)
            spots.append(spot)
            self.press_or_release(int(button), ending, spot)
        self.follow(spots)

    def follow(self, spots):
        self.path = self.path[-1:] + spots
        if spots:
            self.x, self.y = spots[-1]
            self.has_moved = True

    def press_or_release(self, button, ending, spot):
        is_button = button < 3
        is_press = is_button and ending == "M"
        if is_press:
            self.clicks.append(spot)
        if is_button:
            self.is_down = is_press

    def is_over(self, thing):
        return self.has_moved and thing in self.things_under

    def is_near(self, thing, distance):
        place = find_place(thing)
        return self.has_moved and math.hypot(self.x - place.x, self.y - place.y) <= distance

    def way_to(self, thing):
        if not self.has_moved:
            return 0, 0

        place = find_place(thing)
        right, down = place.x - self.x, place.y - self.y
        distance = math.hypot(right, down)
        is_right_under_the_mouse = distance == 0
        if is_right_under_the_mouse:
            return 1, 0

        counts_backwards = thing.group and find_place(thing.group).flipped
        direction = -1 if counts_backwards else 1
        return direction * right / distance, down / distance


def find_unfinished_signal(text):
    ending = re.search(r"\033[^Mm]*$", text)
    return ending.group() if ending else ""
