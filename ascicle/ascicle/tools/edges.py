from typing import NamedTuple

from ascicle.things.corners import find_edges
from ascicle.tools.mistakes import check_has_ground, check_has_size
from ascicle.tools.place import find_place, put_on_screen


class Edges(NamedTuple):
    left: float
    right: float
    top: float
    bottom: float


def find_outer_edges(thing):
    outlines = find_outlines(thing)
    check_has_size(outlines)
    return surround([corner for outline in outlines for corner in outline])


def find_outlines(thing):
    outlines = []
    for part, place in thing.find_parts(find_place(thing)):
        outline = [put_on_screen(corner, place) for corner in part.find_outline()]
        if outline:
            outlines.append(outline)
    return outlines


def surround(corners):
    across, down = zip(*corners)
    return Edges(min(across), max(across), min(down), max(down))


def find_standing_height(thing, ground, at):
    foot = find_foot(thing)
    outlines = find_outlines(ground)
    surfaces = []
    for x in find_spots_under(foot, outlines):
        surfaces += find_highest_surface(outlines, x)
    check_has_ground(surfaces)

    top, bottom = max(surfaces)
    return top if at == "top" else (top + bottom) / 2


def find_foot(thing):
    outlines = find_outlines(thing)
    check_has_size(outlines)
    lowest = max(surround(outline).bottom for outline in outlines)
    feet = [outline for outline in outlines if surround(outline).bottom > lowest - 0.5]
    return surround([corner for outline in feet for corner in outline])


def find_spots_under(foot, outlines):
    evenly_spread = [foot.left + (foot.right - foot.left) * step / 20 for step in range(21)]
    corners = [x for outline in outlines for x, _ in outline if foot.left < x < foot.right]
    return evenly_spread + corners


def find_highest_surface(outlines, x):
    surfaces = []
    for outline in outlines:
        heights = find_edges(tuple((down, across) for across, down in outline), x)
        if heights:
            surfaces.append((heights[0], heights[-1]))
    return [min(surfaces)] if surfaces else []
