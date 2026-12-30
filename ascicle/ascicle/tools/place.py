import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Place:
    x: float = 0
    y: float = 0
    scale: float = 1
    flipped: bool = False
    angle: float = 0
    depth: float = 0


def find_place(thing):
    return place_inside(thing, find_outer_place(thing))


def find_outer_place(thing):
    if thing.group is None:
        return Place()
    return thing.group.find_place_for_parts(find_place(thing.group))


def place_inside(thing, outer_place):
    direction = -1 if outer_place.flipped else 1
    right, down = turn_point(direction * thing.x, thing.y, outer_place.angle)
    return Place(
        x=outer_place.x + right * outer_place.scale,
        y=outer_place.y + down * outer_place.scale,
        scale=outer_place.scale * (thing.scale * thing.nearness),
        flipped=outer_place.flipped != thing.flipped,
        angle=outer_place.angle + direction * thing.angle,
        depth=outer_place.depth + thing.depth * outer_place.scale,
    )


def find_visible_parts(thing):
    parts = thing.find_parts(find_place(thing))
    return [(part, place) for part, place in parts if place.scale > 0]


def find_with_groups(thing):
    found = []
    while thing:
        found.append(thing)
        thing = thing.group
    return found


def find_whole(thing):
    return find_with_groups(thing)[-1]


def find_spot_of(other, thing):
    are_in_the_same_group = thing.group is other.group
    if are_in_the_same_group:
        return other.x, other.y

    place, outer_place = find_place(other), find_outer_place(thing)
    return find_own_step(thing, place.x - outer_place.x, place.y - outer_place.y)


def find_depth_of(other, thing):
    are_in_the_same_group = thing.group is other.group
    if are_in_the_same_group:
        return other.depth

    outer_place = find_outer_place(thing)
    is_hidden = outer_place.scale == 0
    if is_hidden:
        return 0
    return (find_place(other).depth - outer_place.depth) / outer_place.scale


def find_own_step(thing, right, down):
    outer_place = find_outer_place(thing)
    is_hidden = outer_place.scale == 0
    if is_hidden:
        return 0, 0

    own_right, own_down = find_own_direction(thing, right, down)
    return own_right / outer_place.scale, own_down / outer_place.scale


def find_own_direction(thing, right, down):
    outer_place = find_outer_place(thing)
    direction = -1 if outer_place.flipped else 1
    right, down = turn_point(right, down, -outer_place.angle)
    return direction * right, down


def find_screen_direction(thing, own_right, own_down):
    outer_place = find_outer_place(thing)
    direction = -1 if outer_place.flipped else 1
    return turn_point(direction * own_right, own_down, outer_place.angle)


def put_on_screen(corner, place):
    x, y = corner
    direction = -1 if place.flipped else 1
    right, down = turn_point(direction * x, y, place.angle)
    return place.x + right * place.scale, place.y + down * place.scale


def turn_point(x, y, angle):
    if angle == 0:
        return x, y
    across, down = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    return x * across - y * down, x * down + y * across
