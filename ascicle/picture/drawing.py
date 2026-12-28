import itertools
import math
import random
from typing import NamedTuple

from ascicle.picture.colours import find_colours
from ascicle.picture.light import fade_towards_edge, roughness
from ascicle.things.canvas import Text
from ascicle.things.particles import Particles
from ascicle.things.shapes import Backdrop, Shape


class Point(NamedTuple):
    light: float
    colours: list
    character: str | None = None


def draw_solid_part(thing, place, view):
    if isinstance(thing, Backdrop):
        return draw_backdrop(thing, view)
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
    top_colours = find_colours(backdrop.top)
    bottom_colours = find_colours(backdrop.bottom)
    same_every_time = random.Random(1)
    points = {}
    for row, column in itertools.product(range(view.rows), range(view.columns)):
        is_bottom_colour = same_every_time.random() < (row + 0.5) / view.rows
        colours = bottom_colours if is_bottom_colour else top_colours
        light = backdrop.brightness * same_every_time.uniform(0.7, 1)
        points |= fill_cell(row, column, Point(light, colours))
    return points


def fill_cell(row, column, point):
    return {(row, column, part): point for part in ("top", "middle", "bottom")}


def draw_particles(particles, view):
    colours = find_colours(particles.colour)
    points = {}
    for (row, column), thickness in cloud_thickness(particles, view).items():
        light = 1 - math.exp(-thickness)
        points |= fill_cell(row, column, Point(light, colours))
    return points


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
    columns = view.columns_between(particle.x - radius, particle.x + radius)
    puff = {}
    for row in view.rows_between(particle.y - radius, particle.y + radius):
        down = (view.y_of(row) - particle.y) / radius
        for column in columns:
            right = (view.x_of(column) - particle.x) / radius
            puff[row, column] = strength * fade_towards_edge(math.hypot(right, down))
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
    points = {}
    for spot, x, y in view.points_around(place, visible_width, visible_height):
        own_x = x * own_width / visible_width
        own_y = y * own_height / visible_height
        light = shape.light_at(own_x, own_y)
        if light > 0:
            points[spot] = Point(finish_light(light, shape, own_x, own_y), colours)
    return points


def finish_light(light, shape, x, y):
    is_glowing = shape.glow > 0
    if is_glowing:
        light = 0.7 + 0.3 * light
    if shape.grain:
        light *= 1 + shape.grain * roughness(x, y)
    return light * shape.brightness


def draw_glow(shape, place, view):
    own_width, own_height = shape.size()
    is_gone = own_width <= 0 or own_height <= 0 or place.scale <= 0
    if is_gone:
        return {}

    width = (own_width + 2 * shape.glow) * place.scale
    height = (own_height + 2 * shape.glow) * place.scale
    colours = find_colours(shape.colour)
    points = {}
    for spot, x, y in view.points_around(place, width, height):
        distance = shape.distance_from(x / place.scale, y / place.scale) / shape.glow
        nearness = max(0, 1 - distance)
        points[spot] = Point(0.6 * shape.brightness * nearness**2, colours)
    return points
