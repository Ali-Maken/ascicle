from ascicle.picture.colours import check_colour
from ascicle.things.mistakes import check_sprite
from ascicle.things.thing import Thing


class Sprite(Thing):
    stays_upright = True

    def __init__(self, *versions, x=0, y=0, height=10, scale=1, colour="white", brightness=1, flat=False, layer=0):
        check_sprite(versions)
        check_colour(colour)
        super().__init__(x, y, layer, scale)
        self.versions = versions
        self.height = height
        self.colour = colour
        self.brightness = brightness
        self.flat = flat

    def find_outline(self):
        rows = split_into_rows(max(self.versions, key=len))
        letter_height = self.height / len(rows)
        middle = len(rows[0]) / 2
        left_side, right_side = [], []
        for number, row in enumerate(rows):
            if row.strip():
                left = (len(row) - len(row.lstrip()) - middle) * letter_height / 2
                right = (len(row.rstrip()) - middle) * letter_height / 2
                top = number * letter_height - self.height / 2
                left_side += [(left, top), (left, top + letter_height)]
                right_side += [(right, top), (right, top + letter_height)]
        return left_side + right_side[::-1]


def split_into_rows(drawing):
    rows = drawing.removeprefix("\n").removesuffix("\n").split("\n")
    longest_row = max(len(row) for row in rows)
    return [row.ljust(longest_row) for row in rows]
