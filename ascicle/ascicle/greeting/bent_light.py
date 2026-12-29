import math
from functools import lru_cache
from typing import NamedTuple

SEEN_FROM_ABOVE = math.radians(7)
DISC_START, DISC_END = 6, 19
SMALL_TURN = 0.01


class Glow(NamedTuple):
    distance: float
    angle: float
    light: float


def find_glowing_gas(right, up):
    from_middle = math.hypot(right, up) or 0.01
    path = follow_light(round(from_middle, 2))
    first_turn = math.atan2(math.sin(SEEN_FROM_ABOVE), -up / from_middle * math.cos(SEEN_FROM_ABOVE))

    glowing, still_visible = [], 1
    for turn in (first_turn, first_turn + math.pi):
        distance = find_distance(path, turn)
        is_on_disc = DISC_START < distance < DISC_END
        if is_on_disc:
            thickness = min(1, (DISC_END - distance) / 6)
            light = still_visible * thickness * find_brightness(distance, right)
            glowing.append(Glow(distance, find_angle_on_disc(turn, right, up), light))
            still_visible *= 1 - thickness

    is_on_thin_ring = abs(from_middle - math.sqrt(27)) < 0.2
    if is_on_thin_ring:
        hottest = 8.2
        light = 0.2 * still_visible * find_brightness(hottest, right)
        glowing.append(Glow(hottest, math.atan2(right, up), light))
    return glowing


@lru_cache(maxsize=10_000)
def follow_light(from_middle):
    closeness, change = 0, 1 / from_middle
    path = [closeness]
    for _ in range(round(2 * math.pi / SMALL_TURN)):
        change += SMALL_TURN / 2 * bend(closeness)
        closeness += SMALL_TURN * change
        change += SMALL_TURN / 2 * bend(closeness)
        path.append(closeness)
        has_fallen_in = closeness >= 0.5
        has_flown_away = closeness <= 0
        if has_fallen_in or has_flown_away:
            break
    return path


def bend(closeness):
    return 3 * closeness**2 - closeness


def find_distance(path, turn):
    step = round(turn / SMALL_TURN)
    has_ended = step >= len(path) or path[step] <= 0
    return math.inf if has_ended else 1 / path[step]


def find_angle_on_disc(turn, right, up):
    from_middle = math.hypot(right, up)
    to_the_right = math.sin(turn) * right / from_middle
    upwards = math.sin(turn) * up / from_middle
    towards_us = math.cos(turn) * math.cos(SEEN_FROM_ABOVE) - upwards * math.sin(SEEN_FROM_ABOVE)
    return math.atan2(to_the_right, towards_us)


def find_brightness(distance, right):
    heat = (DISC_START / distance) ** 3 * (1 - math.sqrt(DISC_START / distance))
    slowed_by_gravity = math.sqrt(1 - 3 / distance)
    moving_away = distance**-1.5 * right * math.cos(SEEN_FROM_ABOVE)
    colour_shift = slowed_by_gravity / (1 + moving_away)
    return heat * colour_shift**4
