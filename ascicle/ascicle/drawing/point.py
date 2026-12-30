from typing import NamedTuple

from ascicle.things.light import SMOOTH_LETTERS

PARTS = "top", "middle", "bottom"


class Point(NamedTuple):
    light: float
    colours: tuple
    character: str | None = None
    letters: str = SMOOTH_LETTERS


NOTHING = Point(light=0, colours=None)


def fill_cell(row, column, point):
    return {(row, column, part): point for part in PARTS}
