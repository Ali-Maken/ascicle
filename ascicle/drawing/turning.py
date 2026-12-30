import math

from ascicle.tools.place import turn_point


def find_size_when_turned(width, height, angle):
    if angle == 0:
        return width, height
    across, down = abs(math.cos(math.radians(angle))), abs(math.sin(math.radians(angle)))
    return width * across + height * down, width * down + height * across


def turn_back(spots, angle):
    if angle == 0:
        return spots
    across, down = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    return ((spot, x * across + y * down, y * across - x * down) for spot, x, y in spots)


def turn_corners(corners, growth_x, growth_y, angle):
    return tuple(turn_point(x * growth_x, y * growth_y, angle) for x, y in corners)
