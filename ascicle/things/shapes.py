import copy
import math

from ascicle.picture.colours import check_colour
from ascicle.picture.light import light_from_upper_left
from ascicle.things.mistakes import check_polygon
from ascicle.things.thing import Thing


class Backdrop(Thing):
    def __init__(self, top="black", bottom="navy", brightness=0.35, layer=-100):
        check_colour(top)
        check_colour(bottom)
        super().__init__(x=0, y=0, layer=layer)
        self.top = top
        self.bottom = bottom
        self.brightness = brightness


class Shape(Thing):
    def __init__(self, x=0, y=0, width=10, height=10, colour="grey", brightness=1, glow=0, grain=0, layer=0):
        check_colour(colour)
        super().__init__(x, y, layer)
        self.width = width
        self.height = height
        self.colour = colour
        self.brightness = brightness
        self.glow = glow
        self.grain = grain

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
        return light_from_upper_left(tilt_x, tilt_y)


class Ring(RoundShape):
    def __init__(self, thickness=2, **settings):
        super().__init__(**settings)
        self.thickness = thickness

    def light_at(self, x, y):
        right = x / (self.width / 2)
        down = y / (self.height / 2)
        distance = math.hypot(right, down)
        half_thickness = min(self.thickness / self.width, 0.5)
        is_in_hole_or_outside = distance <= 1 - 2 * half_thickness or distance >= 1
        if is_in_hole_or_outside:
            return 0

        bulge = (distance - 1 + half_thickness) / half_thickness
        return light_from_upper_left(bulge * right / distance, bulge * down / distance)


class Box(Shape):
    def light_at(self, x, y):
        tilt_x = x / (self.width / 2)
        tilt_y = y / (self.height / 2)
        is_outside = max(abs(tilt_x), abs(tilt_y)) > 1
        if is_outside:
            return 0
        return light_from_upper_left(tilt_x**5, tilt_y**5)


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
        return light_from_upper_left(x / width, y / height)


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
