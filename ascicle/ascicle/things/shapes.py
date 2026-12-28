import copy
import math

from ascicle.picture.colours import check_colour
from ascicle.picture.light import FROM_THE_FRONT, UPPER_LEFT, light_from
from ascicle.things.mistakes import check_polygon
from ascicle.things.thing import Thing, find_place


class Backdrop(Thing):
    def __init__(self, top="black", bottom="navy", middle=None, brightness=0.35, layer=-100):
        for colour in (top, bottom, middle or top):
            check_colour(colour)
        super().__init__(x=0, y=0, layer=layer)
        self.top = top
        self.middle = middle
        self.bottom = bottom
        self.brightness = brightness


class Shape(Thing):
    def __init__(
        self,
        x=0,
        y=0,
        width=10,
        height=10,
        scale=1,
        colour="grey",
        brightness=1,
        flat=False,
        glow=0,
        grain=0,
        lit_by=None,
        layer=0,
    ):
        check_colour(colour)
        super().__init__(x, y, layer, scale)
        self.width = width
        self.height = height
        self.colour = colour
        self.brightness = brightness
        self.flat = flat
        self.glow = glow
        self.grain = grain
        self.lit_by = lit_by
        self.light_direction = UPPER_LEFT

    def blink(self, seconds=2):
        full_brightness = self.brightness

        def switch(shape, scene):
            is_on = scene.time % seconds < seconds / 2
            shape.brightness = full_brightness if is_on else full_brightness / 2

        self.every_frame(switch)

    def face_the_light(self):
        is_glowing = self.glow > 0
        if is_glowing:
            self.light_direction = FROM_THE_FRONT
        elif self.lit_by:
            self.light_direction = find_direction(find_place(self), find_place(self.lit_by))
        else:
            self.light_direction = UPPER_LEFT

    def shade(self, tilt_x, tilt_y):
        if self.flat:
            return 1
        return light_from(self.light_direction, tilt_x, tilt_y)

    def size(self):
        return self.width, self.height

    def mirrored(self):
        return self

    def distance_from(self, x, y):
        width, height = self.size()
        beside = max(0, abs(x) - width / 2)
        above_or_below = max(0, abs(y) - height / 2)
        return math.hypot(beside, above_or_below)


class RoundShape(Shape):
    def distance_from(self, x, y):
        distance_in_radiuses = math.hypot(x / (self.width / 2), y / (self.height / 2))
        is_inside = distance_in_radiuses <= 1
        if is_inside:
            return 0
        return math.hypot(x, y) * (1 - 1 / distance_in_radiuses)


class Ball(RoundShape):
    def light_at(self, x, y):
        tilt_x = x / (self.width / 2)
        tilt_y = y / (self.height / 2)
        is_outside = math.hypot(tilt_x, tilt_y) >= 1
        if is_outside:
            return 0
        return self.shade(tilt_x, tilt_y)


class Ring(RoundShape):
    def __init__(self, thickness=2, **settings):
        super().__init__(**settings)
        self.thickness = thickness

    def light_at(self, x, y):
        outer, inner = self.edges_towards(x, y)
        is_in_hole_or_outside = outer <= 1 or inner >= 1
        if is_in_hole_or_outside:
            return 0

        middle = (outer + inner) / 2
        bulge = (1 - middle) / (outer - middle)
        distance_in_radiuses = 1 / outer
        right = x / (self.width / 2) / distance_in_radiuses
        down = y / (self.height / 2) / distance_in_radiuses
        return self.shade(bulge * right, bulge * down)

    def distance_from(self, x, y):
        outer, inner = self.edges_towards(x, y)
        is_in_hole = inner > 1
        if is_in_hole:
            return math.hypot(x, y) * (inner - 1)
        return super().distance_from(x, y)

    def edges_towards(self, x, y):
        hole_width = max(0.001, self.width - 2 * self.thickness)
        hole_height = max(0.001, self.height - 2 * self.thickness)
        x, y = x or 0.001, y or 0.001
        outer = 1 / math.hypot(x / (self.width / 2), y / (self.height / 2))
        inner = 1 / math.hypot(x / (hole_width / 2), y / (hole_height / 2))
        return outer, inner


class Box(Shape):
    def light_at(self, x, y):
        tilt_x = x / (self.width / 2)
        tilt_y = y / (self.height / 2)
        is_outside = max(abs(tilt_x), abs(tilt_y)) > 1
        if is_outside:
            return 0
        return self.shade(tilt_x**5, tilt_y**5)


class Polygon(Shape):
    def __init__(self, points, **settings):
        check_polygon(points, settings)
        super().__init__(**settings)
        self.points = tuple(points)

    def size(self):
        widest = max(abs(x) for x, y in self.points)
        highest = max(abs(y) for x, y in self.points)
        return widest * 2, highest * 2

    def mirrored(self):
        mirror_image = copy.copy(self)
        mirror_image.points = tuple((-x, y) for x, y in self.points)
        return mirror_image

    def light_at(self, x, y):
        if not is_inside(self.points, x, y):
            return 0
        width, height = self.size()
        return self.shade(x / width, y / height)


class Drawn(Shape):
    def __init__(self, light_at, still=False, **settings):
        super().__init__(**settings)
        self.light_at = light_at
        self.still = still

    def mirrored(self):
        mirror_image = copy.copy(self)
        mirror_image.light_at = lambda x, y: self.light_at(-x, y)
        return mirror_image


def is_inside(points, x, y):
    corners = list(points)
    next_corners = corners[1:] + corners[:1]
    edges_to_the_right = 0
    for (start_x, start_y), (end_x, end_y) in zip(corners, next_corners):
        is_at_this_height = (start_y > y) != (end_y > y)
        if is_at_this_height:
            edge_x = start_x + (end_x - start_x) * (y - start_y) / (end_y - start_y)
            edges_to_the_right += edge_x > x
    return edges_to_the_right % 2 == 1


def find_direction(place, light_place):
    right = light_place.x - place.x
    down = light_place.y - place.y
    distance = math.hypot(right, down) or 1
    return 0.6 * right / distance, 0.6 * down / distance
