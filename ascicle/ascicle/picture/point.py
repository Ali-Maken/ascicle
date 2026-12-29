from typing import NamedTuple


PARTS = "top", "middle", "bottom"


class Point(NamedTuple):
    light: float
    colours: tuple
    character: str | None = None
    letters: str = ".:-=+*#%@"


NOTHING = Point(light=0, colours=None)


def fill_cell(row, column, point):
    return {(row, column, part): point for part in PARTS}
