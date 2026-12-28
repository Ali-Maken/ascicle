import math
import random
from functools import lru_cache


def light_from_upper_left(tilt_x, tilt_y):
    tilt_forward = math.sqrt(max(0, 1 - tilt_x**2 - tilt_y**2))
    return max(0.12, 0.3 - 0.4 * tilt_x - 0.3 * tilt_y + 0.45 * tilt_forward)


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
