import random

from ascicle import Drawn, slide


def add_range(scene, peaks, colour, speed):
    ridge = make_rugged(peaks)
    for x in (-100, 0, 100):
        light_at = light_up(ridge, x)
        mountains = Drawn(light_at, x=x, y=55, width=100, height=2 * max(ridge), colour=colour, still=True)
        slide(mountains, speed)
        scene.add(mountains)


def make_rugged(ridge):
    for roughness in (4, 2, 2, 1, 1):
        finer = []
        for place, height in enumerate(ridge):
            dip = (ridge[place - 1] + height) / 2 - random.uniform(0, roughness)
            finer += [dip, height]
        ridge = finer
    return ridge


def light_up(ridge, middle):
    def light_at(x, y):
        place = round((middle + x) / 300 * len(ridge))
        height = abs(y)
        is_above_the_ridge = height > ridge[place]
        if is_above_the_ridge:
            return 0

        slope = place - round(height / 2)
        is_snow = height > 16 + ridge[slope] * 3 % 10
        is_sunny = ridge[slope] < ridge[slope - 4]
        light = 0.4 + 0.4 * is_snow + 0.2 * is_sunny
        is_reflection = y > 0
        return light * 0.7 if is_reflection else light

    return light_at
