import math

from ascicle.light import light_from_upper_left


class Ball:
    def __init__(self, x=0, y=0, width=10, height=10, colour="grey"):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.colour = colour

    def light_at(self, x, y):
        tilt_x = x / (self.width / 2)
        tilt_y = y / (self.height / 2)
        is_outside = math.hypot(tilt_x, tilt_y) >= 1
        if is_outside:
            return 0
        return light_from_upper_left(tilt_x, tilt_y)
