import itertools
import math
import random

from ascicle.picture.colours import blend_colours, find_colours, pick_colour
from ascicle.picture.point import Point, fill_cell
from ascicle.tools.place import put_on_screen


def draw_backdrop(backdrop, place, view):
    same_every_time = random.Random(1)
    points = {}
    for row, column in itertools.product(range(view.rows), range(view.columns)):
        way_down = (row + same_every_time.uniform(-1, 2)) / view.rows
        own_way_down = 0.5 + (way_down - 0.5 - (place.y - 50) / 100) / place.scale
        colour = find_sky_colour(backdrop, min(1, max(0, own_way_down)))
        light = backdrop.brightness * same_every_time.uniform(0.7, 1)
        points |= fill_cell(row, column, Point(round(light, 4), (colour,)))
    return points


def find_sky_colour(backdrop, way_down):
    top = pick_colour(find_colours(backdrop.top), backdrop.brightness)
    bottom = pick_colour(find_colours(backdrop.bottom), backdrop.brightness)
    if backdrop.middle is None:
        return blend_colours(top, bottom, round(way_down, 2))

    middle = pick_colour(find_colours(backdrop.middle), backdrop.brightness)
    is_upper_half = way_down < 0.5
    if is_upper_half:
        return blend_colours(top, middle, round(way_down * 2, 2))
    return blend_colours(middle, bottom, round(way_down * 2 - 1, 2))


def draw_stars(stars, place, view):
    colours = find_colours(stars.colour)
    same_every_time = random.Random(2)
    points = {}
    for star in range(stars.count):
        row = same_every_time.randrange(view.rows)
        column = same_every_time.randrange(view.columns)
        row, column = move_star(row, column, place, view)
        character = same_every_time.choice("....+*")
        light = 0.6 + 0.4 * math.sin(stars.time * 2 + star)
        points |= fill_cell(row, column, Point(round(light, 4), colours, character))
    return points


def move_star(row, column, place, view):
    is_in_its_usual_place = (place.x, place.y, place.scale, place.angle) == (0, 50, 1, 0)
    if is_in_its_usual_place:
        return row, column
    x, y = put_on_screen((view.x_of(column), view.y_of(row) - 50), place)
    return view.row_of(y) % view.rows, view.column_of(x) % view.columns
