import random

from ascicle import Polygon


def add_with_reflection(land, ridge, brightness, **surface):
    upright = [(x, -height) for x, height in ridge]
    upside_down = [(x, height * 0.6) for x, height in ridge]
    land.add(Polygon(upright, flat=True, brightness=brightness, **surface))
    land.add(Polygon(upside_down, flat=True, brightness=brightness * 0.7, **surface))


def make_rough_line(corners):
    line = [corners[0]]
    for start, end in zip(corners, corners[1:]):
        for step in (0.25, 0.5, 0.75):
            x, height = find_point_between(start, end, step)
            line.append((x + random.uniform(-1, 1), height + random.uniform(-1.5, 1.5)))
        line.append(end)
    return line


def find_point_between(start, end, share):
    return start[0] + (end[0] - start[0]) * share, start[1] + (end[1] - start[1]) * share
