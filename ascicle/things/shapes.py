import math

from ascicle.picture.light import light_from_upper_left
from ascicle.things.thing import Thing


class Backdrop(Thing):
    def __init__(self, top="black", bottom="navy", brightness=0.35, layer=-100):
        super().__init__(x=0, y=0, layer=layer)
        self.top = top
        self.bottom = bottom
        self.brightness = brightness


class Shape(Thing):
    has_two_sides = False

    def __init__(self, x=0, y=0, width=10, height=10, colour="grey", brightness=1, layer=0):
        super().__init__(x, y, layer)
        self.width = width
        self.height = height
        self.colour = colour
        self.brightness = brightness


class Ball(Shape):
    def light_at(self, x, y):
        tilt_x = x / (self.width / 2)
        tilt_y = y / (self.height / 2)
        is_outside = math.hypot(tilt_x, tilt_y) >= 1
        if is_outside:
            return 0
        return light_from_upper_left(tilt_x, tilt_y)


class Box(Shape):
    def light_at(self, x, y):
        tilt_x = x / (self.width / 2)
        tilt_y = y / (self.height / 2)
        is_outside = max(abs(tilt_x), abs(tilt_y)) > 1
        if is_outside:
            return 0
        return light_from_upper_left(tilt_x**5, tilt_y**5)


class Ring(Shape):
    def __init__(self, x=0, y=0, width=10, height=10, thickness=2, colour="grey", brightness=1, layer=0):
        super().__init__(x, y, width, height, colour, brightness, layer)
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


class Drawn(Shape):
    has_two_sides = True

    def __init__(self, light_at, x=0, y=0, width=10, height=10, colour="grey", brightness=1, layer=0, still=False):
        super().__init__(x, y, width, height, colour, brightness, layer)
        self.light_at = light_at
        self.still = still
