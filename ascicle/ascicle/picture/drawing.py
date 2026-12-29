import math

from ascicle.picture.colours import find_colours
from ascicle.picture.light import fade_towards_edge, roughness
from ascicle.picture.outline import draw_outline
from ascicle.picture.point import SMOOTH_LETTERS, Point, fill_cell
from ascicle.picture.sky import draw_backdrop, draw_stars
from ascicle.picture.turning import find_size_when_turned, turn_back, turn_corners
from ascicle.picture.writing import draw_sprite, draw_text
from ascicle.things.canvas import Text
from ascicle.things.mistakes import check_letters, check_light
from ascicle.things.particles import Particles
from ascicle.things.shapes import Box, Drawn, Polygon, Shape, StraightShape
from ascicle.things.sky import Backdrop, Stars
from ascicle.things.sprite import Sprite
from ascicle.tools.mistakes import check_can_turn


def draw_thing(thing, place, view):
    if isinstance(thing, Particles):
        return draw_particles(thing, view)
    return draw_solid_part(thing, place, view), draw_soft_part(thing, place, view)


def draw_solid_part(thing, place, view):
    if isinstance(thing, Backdrop):
        return draw_backdrop(thing, place, view)
    if isinstance(thing, Stars):
        return draw_stars(thing, place, view)
    if place.angle:
        check_can_turn([thing])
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
    if place.angle:
        spots = find_turned_spots(shape, place, width, height, view)
    elif isinstance(shape, Box):
        spots = view.spots_in_box(place, width, height)
    else:
        spots = view.spots_in_polygon(shape, place, width, height)
    return dict.fromkeys(spots, shade_point(1, shape, 0, 0, find_colours(shape.colour)))


def find_turned_spots(shape, place, width, height, view):
    own_width, own_height = shape.find_size()
    turned = Polygon(turn_corners(shape.find_outline(), width / own_width, height / own_height, place.angle))
    return view.spots_in_polygon(turned, place, *turned.find_size())


def shade_every_point(shape, place, width, height, view):
    own_width, own_height = shape.find_size()
    colours = find_colours(shape.colour)
    is_made_by_the_user = isinstance(shape, Drawn)
    points = {}
    spots = view.points_around(place, *find_size_when_turned(width, height, place.angle))
    for spot, x, y in turn_back(spots, place.angle):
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
    cells = view.cells_around(place, *find_size_when_turned(width, height, place.angle))
    for (row, column), x, y in turn_back(cells, place.angle):
        distance = shape.distance_from(x / place.scale, y / place.scale) / shape.glow
        nearness = 1 - distance
        if nearness > 0:
            points |= fill_cell(row, column, Point(round(0.6 * shape.brightness * nearness**2, 4), colours))
    return points
