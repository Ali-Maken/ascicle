import math


def fade_towards_edge(distance):
    is_outside = distance >= 1
    if is_outside:
        return 0
    return (1 - distance**2) ** 2


def light_from_upper_left(tilt_x, tilt_y):
    tilt_forward = math.sqrt(max(0, 1 - tilt_x**2 - tilt_y**2))
    return max(0.12, 0.3 - 0.4 * tilt_x - 0.3 * tilt_y + 0.45 * tilt_forward)
