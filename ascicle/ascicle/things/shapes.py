import copy
import math

from ascicle.picture.colours import check_colour
from ascicle.picture.light import FROM_THE_FRONT, UPPER_LEFT, find_direction, light_from
from ascicle.picture.point import SMOOTH_LETTERS
from ascicle.things.corners import find_box_corners, find_polygon_size, is_inside
from ascicle.things.mistakes import check_letters, check_polygon
from ascicle.things.thing import Thing
from ascicle.tools.place import find_place, turn_point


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
        letters=SMOOTH_LETTERS,
        layer=0,
    ):
        check_colour(colour)
        check_letters(letters)
        super().__init__(x, y, layer, scale)
        self.width = width
        self.height = height
        self.colour = colour
        self.brightness = brightness
        self.flat = flat
        self.glow = glow
        self.grain = grain
        self.lit_by = lit_by
        self.letters = letters
        self.light_direction = UPPER_LEFT

    def facing_the_light(self, place):
        lit_shape = copy.copy(self)
        lit_shape.light_direction = turn_point(*self.find_light_direction(place), -place.angle)
        return lit_shape

    def find_light_direction(self, place):
        is_glowing = self.glow > 0
        if is_glowing:
            return FROM_THE_FRONT
        if self.lit_by:
            return find_direction(place, find_place(self.lit_by))
        return UPPER_LEFT

    def shade(self, tilt_x, tilt_y):
        if self.flat:
            return 1
        return light_from(self.light_direction, tilt_x, tilt_y)

    def find_size(self):
        return self.width, self.height

    def find_outline(self):
        return find_box_corners(self.width, self.height)

    def mirrored(self):
        return self

    def distance_from(self, x, y):
        width, height = self.find_size()
        beside = max(0, abs(x) - width / 2)
        above_or_below = max(0, abs(y) - height / 2)
        return math.hypot(beside, above_or_below)


class RoundShape(Shape):
    def find_outline(self):
        ways = [step / 32 * math.pi for step in range(64)]
        return [(self.width / 2 * math.cos(way), self.height / 2 * math.sin(way)) for way in ways]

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


class StraightShape(Shape):
    def __init__(self, *place_and_size, outline=None, **settings):
        super().__init__(*place_and_size, **settings)
        if outline:
            check_colour(outline)
        self.outline = outline


class Box(StraightShape):
    def light_at(self, x, y):
        tilt_x = x / (self.width / 2)
        tilt_y = y / (self.height / 2)
        is_outside = max(abs(tilt_x), abs(tilt_y)) > 1
        if is_outside:
            return 0
        return self.shade(tilt_x**5, tilt_y**5)


class Polygon(StraightShape):
    def __init__(self, points, **settings):
        check_polygon(points, settings)
        super().__init__(**settings)
        self.points = tuple((x, y) for x, y in points)

    def find_size(self):
        return find_polygon_size(tuple(self.points))

    def find_outline(self):
        return self.points

    def mirrored(self):
        mirror_image = copy.copy(self)
        mirror_image.points = tuple((-x, y) for x, y in self.points)
        return mirror_image

    def light_at(self, x, y):
        if not is_inside(self.points, x, y):
            return 0
        width, height = self.find_size()
        return self.shade(x / width, y / height)


class Drawn(Shape):
    def __init__(self, light_at, still=False, **settings):
        super().__init__(**settings)
        self.light_at = light_at
        self.still = still

    def find_outline(self):
        tops, bottoms = [], []
        for x in spread_out(self.width, count=40):
            filled = [y for y in spread_out(self.height, count=100) if self.light_at(x, y) > 0]
            if filled:
                tops.append((x, filled[0]))
                bottoms.append((x, filled[-1]))
        return tops + bottoms[::-1]

    def mirrored(self):
        mirror_image = copy.copy(self)
        mirror_image.light_at = lambda x, y: self.light_at(-x, y)
        return mirror_image


def spread_out(size, count):
    return [size * (step / count - 0.5) for step in range(count + 1)]
