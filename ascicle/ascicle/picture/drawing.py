import itertools
import math
import random
from typing import NamedTuple

from ascicle.picture.colours import blend_colours, find_colours, pick_colour
from ascicle.picture.light import fade_towards_edge, roughness
from ascicle.things.canvas import Text
from ascicle.things.particles import Particles
from ascicle.things.shapes import Backdrop, Box, Polygon, Shape
from ascicle.things.stars import Stars


class Point(NamedTuple):
    light: float
    colours: tuple
    character: str | None = None
    behind: tuple | None = None


def draw_solid_part(thing, place, view):
    if isinstance(thing, Backdrop):
        return draw_backdrop(thing, view)
    if isinstance(thing, Stars):
        return draw_stars(thing, view)
    if isinstance(thing, Text):
        return draw_text(thing, place, view)
    if isinstance(thing, Shape):
        return draw_shape(thing, place, view)
    return {}


def draw_soft_part(thing, place, view):
    if isinstance(thing, Particles):
        return draw_particles(thing, view)
    is_glowing = isinstance(thing, Shape) and thing.glow > 0
    if is_glowing:
        return draw_glow(thing, place, view)
    return {}


def draw_backdrop(backdrop, view):
    same_every_time = random.Random(1)
    points = {}
    for row, column in itertools.product(range(view.rows), range(view.columns)):
        way_down = (row + same_every_time.uniform(-1, 2)) / view.rows
        colour = find_sky_colour(backdrop, min(1, max(0, way_down)))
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


def fill_cell(row, column, point):
    return {(row, column, part): point for part in ("top", "middle", "bottom")}


def draw_stars(stars, view):
    colours = find_colours(stars.colour)
    same_every_time = random.Random(2)
    points = {}
    for star in range(stars.count):
        row = same_every_time.randrange(view.rows)
        column = same_every_time.randrange(view.columns)
        character = same_every_time.choice("....+*")
        light = 0.6 + 0.4 * math.sin(stars.time * 2 + star)
        points |= fill_cell(row, column, Point(round(light, 4), colours, character))
    return points


def draw_particles(particles, view):
    colours = find_colours(particles.colour)
    cells = {}
    for cell, thickness in cloud_thickness(particles, view).items():
        light = 1 - math.exp(-thickness)
        cells[cell] = Point(round(light, 4), colours)
    return cells


def cloud_thickness(particles, view):
    cloud = {}
    for particle in particles.alive:
        for cell, thickness in puff_thickness(particle, view).items():
            cloud[cell] = cloud.get(cell, 0) + thickness * particles.thickness
    return cloud


def puff_thickness(particle, view):
    is_gone = particle.size <= 0
    if is_gone:
        return {}

    radius = max(particle.size / 2, view.smallest_size)
    strength = 1 - particle.age / particle.lifetime
    puff = {}
    for cell, x, y in view.cells_around(particle, radius * 2, radius * 2):
        puff[cell] = strength * fade_towards_edge(math.hypot(x, y) / radius)
    return puff


def draw_text(text, place, view):
    lines = text.text.split("\n")
    longest_line = max(len(line) for line in lines)
    first_row = view.row_of(place.y) - (len(lines) - 1) // 2
    first_column = view.column_of(place.x) - longest_line // 2
    colours = find_colours(text.colour)
    points = {}
    for row, line in enumerate(lines, start=first_row):
        points |= draw_line(line, row, first_column, colours)
    return points


def draw_line(line, row, first_column, colours):
    points = {}
    for column, character in enumerate(line, start=first_column):
        is_visible = character != " "
        if is_visible:
            points |= fill_cell(row, column, Point(1, colours, character))
    return points


def draw_shape(shape, place, view):
    own_width, own_height = shape.size()
    width = own_width * place.scale
    height = own_height * place.scale
    is_gone = width <= 0 or height <= 0
    if is_gone:
        return {}

    visible_width = max(width, view.smallest_size)
    visible_height = max(height, view.smallest_size)
    shape = shape.mirrored() if place.flipped else shape
    colours = find_colours(shape.colour)
    is_evenly_lit = shape.flat and not shape.grain
    even_point = Point(round(finish_light(1, shape, 0, 0), 4), colours)
    if is_evenly_lit and isinstance(shape, Box):
        return dict.fromkeys(view.spots_in_box(place, visible_width, visible_height), even_point)
    if is_evenly_lit and isinstance(shape, Polygon):
        return dict.fromkeys(view.spots_in_polygon(shape, place, visible_width, visible_height), even_point)

    points = {}
    for spot, x, y in view.points_around(place, visible_width, visible_height):
        own_x = x * own_width / visible_width
        own_y = y * own_height / visible_height
        light = shape.light_at(own_x, own_y)
        if light > 0:
            points[spot] = Point(round(finish_light(light, shape, own_x, own_y), 4), colours)
    return points


def finish_light(light, shape, x, y):
    is_glowing = shape.glow > 0
    if is_glowing:
        light = 0.7 + 0.4 * light
    if shape.grain:
        light *= 1 + shape.grain * roughness(x, y)
    return light * shape.brightness


def draw_glow(shape, place, view):
    own_width, own_height = shape.size()
    is_gone = own_width <= 0 or own_height <= 0 or place.scale <= 0 or shape.brightness <= 0
    if is_gone:
        return {}

    width = (own_width + 2 * shape.glow) * place.scale
    height = (own_height + 2 * shape.glow) * place.scale
    colours = find_colours(shape.colour)
    cells = {}
    for cell, x, y in view.cells_around(place, width, height):
        distance = shape.distance_from(x / place.scale, y / place.scale) / shape.glow
        nearness = 1 - distance
        if nearness > 0:
            cells[cell] = Point(round(0.6 * shape.brightness * nearness**2, 4), colours)
    return cells
