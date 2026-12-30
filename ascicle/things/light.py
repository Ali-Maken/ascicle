import math
import random
from functools import lru_cache

from ascicle.tools.place import turn_point

SMOOTH_LETTERS = ".:-=+*#%@"
UPPER_LEFT = (-0.4, -0.3, 0.45)
FROM_THE_FRONT = (0, 0, 0.45)


def light_from(direction, tilt_x, tilt_y):
    light_x, light_y, light_forward = direction
    tilt_forward = math.sqrt(max(0, 1 - tilt_x**2 - tilt_y**2))
    return max(0.12, 0.3 + light_x * tilt_x + light_y * tilt_y + light_forward * tilt_forward)


def light_from_upper_left(tilt_x, tilt_y):
    return light_from(UPPER_LEFT, tilt_x, tilt_y)


def find_direction(place, light_place):
    right = light_place.x - place.x
    down = light_place.y - place.y
    forward = light_place.depth - place.depth
    distance = math.hypot(right, down, forward) or 1
    return 0.6 * right / distance, 0.6 * down / distance, 0.45 + 0.6 * forward / distance


def turn_light(direction, angle):
    right, down, forward = direction
    return *turn_point(right, down, angle), forward


def fade_towards_edge(distance):
    is_outside = distance >= 1
    if is_outside:
        return 0
    return (1 - distance**2) ** 2


def roughness(x, y):
    big_bumps = bump_height(x / 7, y / 7)
    small_bumps = bump_height(x / 2.5, y / 2.5)
    return big_bumps + small_bumps - 1


def bump_height(x, y):
    left, top = math.floor(x), math.floor(y)
    upper = blend(random_height(left, top), random_height(left + 1, top), x - left)
    lower = blend(random_height(left, top + 1), random_height(left + 1, top + 1), x - left)
    return blend(upper, lower, y - top)


def blend(start, end, amount):
    return start + (end - start) * amount


@lru_cache(maxsize=50_000)
def random_height(column, row):
    same_every_time = random.Random(f"{column} {row}")
    return same_every_time.random()
