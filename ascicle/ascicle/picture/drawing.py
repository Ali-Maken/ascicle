import itertools
import math
import random

from ascicle.picture.colours import blend_colours, find_colours, pick_colour
from ascicle.picture.light import fade_towards_edge, roughness
from ascicle.picture.outline import draw_outline
from ascicle.picture.point import SMOOTH_LETTERS, Point, fill_cell
from ascicle.picture.writing import draw_sprite, draw_text
from ascicle.things.canvas import Text
from ascicle.things.mistakes import check_letters, check_light
from ascicle.things.particles import Particles
from ascicle.things.shapes import Backdrop, Box, Drawn, Shape, StraightShape
from ascicle.things.sprite import Sprite
from ascicle.things.stars import Stars


def draw_thing(thing, place, view):
    if isinstance(thing, Particles):
        return draw_particles(thing, view)
    return draw_solid_part(thing, place, view), draw_soft_part(thing, place, view)


def draw_solid_part(thing, place, view):
    if isinstance(thing, Backdrop):
        return draw_backdrop(thing, view)
    if isinstance(thing, Stars):
        return draw_stars(thing, view)
    if isinstance(thing, Text):
        return draw_text(thing, place, view)
    if isinstance(thing, Sprite):
        return draw_sprite(thing, place, view)
    if isinstance(thing, Shape):
        points = draw_shape(thing, place, view)
        has_outline = isinstance(thing, StraightShape) and thing.outline
        return points | draw_outline(thing, points, view) if has_outline else points
    return {}


def draw_soft_part(thing, place, view):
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
    letters = particles.letters or SMOOTH_LETTERS
    solid, soft = {}, {}
    for (row, column), thickness in cloud_thickness(particles, view).items():
        light = 1 - math.exp(-thickness)
        hides_what_is_behind = particles.letters and light > 0.3
        part = solid if hides_what_is_behind else soft
        part |= fill_cell(row, column, Point(round(light, 4), colours, letters=letters))
    return solid, soft


def cloud_thickness(particles, view):
    cloud = {}
    for particle in particles.alive:
        for cell, thickness in puff_thickness(particle, view):
            cloud[cell] = cloud.get(cell, 0) + thickness * particles.thickness
    return cloud


def puff_thickness(particle, view):
    is_gone = particle.size <= 0
    if is_gone:
        return

    radius = max(particle.size / 2, view.smallest_size)
    strength = 1 - particle.age / particle.lifetime
    for cell, x, y in view.cells_around(particle, radius * 2, radius * 2):
        yield cell, strength * fade_towards_edge(math.hypot(x, y) / radius)


def draw_shape(shape, place, view):
    check_letters(shape.letters)
    own_width, own_height = shape.find_size()
    width = own_width * place.scale
    height = own_height * place.scale
    is_gone = width <= 0 or height <= 0
    if is_gone:
        return {}

    shape = shape.mirrored() if place.flipped else shape
    width = max(width, view.smallest_size)
    height = max(height, view.smallest_size)
    is_evenly_lit = shape.flat and not shape.grain
    if is_evenly_lit and isinstance(shape, StraightShape):
        return fill_evenly(shape, place, width, height, view)
    return shade_every_point(shape, place, width, height, view)


def fill_evenly(shape, place, width, height, view):
    if isinstance(shape, Box):
        spots = view.spots_in_box(place, width, height)
    else:
        spots = view.spots_in_polygon(shape, place, width, height)
    return dict.fromkeys(spots, shade_point(1, shape, 0, 0, find_colours(shape.colour)))


def shade_every_point(shape, place, width, height, view):
    own_width, own_height = shape.find_size()
    colours = find_colours(shape.colour)
    is_made_by_the_user = isinstance(shape, Drawn)
    points = {}
    for spot, x, y in view.points_around(place, width, height):
        own_x = x * own_width / width
        own_y = y * own_height / height
        light = shape.light_at(own_x, own_y)
        if is_made_by_the_user:
            check_light(light)
        is_lit = light > 0
        if is_lit:
            points[spot] = shade_point(light, shape, own_x, own_y, colours)
    return points


def shade_point(light, shape, x, y, colours):
    return Point(round(finish_light(light, shape, x, y), 4), colours, letters=shape.letters)


def finish_light(light, shape, x, y):
    is_glowing = shape.glow > 0
    if is_glowing:
        light = 0.7 + 0.4 * light
    if shape.grain:
        light *= 1 + shape.grain * roughness(x, y)
    return light * shape.brightness


def draw_glow(shape, place, view):
    own_width, own_height = shape.find_size()
    is_gone = own_width <= 0 or own_height <= 0 or place.scale <= 0 or shape.brightness <= 0
    if is_gone:
        return {}

    width = (own_width + 2 * shape.glow) * place.scale
    height = (own_height + 2 * shape.glow) * place.scale
    colours = find_colours(shape.colour)
    points = {}
    for (row, column), x, y in view.cells_around(place, width, height):
        distance = shape.distance_from(x / place.scale, y / place.scale) / shape.glow
        nearness = 1 - distance
        if nearness > 0:
            points |= fill_cell(row, column, Point(round(0.6 * shape.brightness * nearness**2, 4), colours))
    return points
