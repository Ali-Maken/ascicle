import math
import random

from ascicle import Ball, Drawn, Polygon


def add_lake(scene):
    def shine(x, y):
        distance = math.hypot(x - scene.mouse.x, 2 * (y + 75 - scene.mouse.y))
        is_near_the_mouse = scene.mouse.y > 55 and distance < 34
        is_on_a_ripple = math.sin(distance / 1.8 - scene.time * 3) > 0.4
        if is_near_the_mouse and is_on_a_ripple:
            return 0.9 - distance / 60

        waves = math.sin(x / 9 + scene.time) + math.sin(y * 2 - scene.time * 0.7) + math.sin(x / 4 - y)
        is_glint = waves > 2.2
        return 0.6 if is_glint else 0

    scene.add(Drawn(shine, y=75, width=scene.right * 2, height=38, colour="pink"))


def add_shore(scene):
    for x, width, height in [(-65, 140, 18), (0, 300, 8), (75, 110, 18)]:
        scene.add(Ball(x=x, y=103, width=width, height=height, colour="midnight teal", flat=True, brightness=0.2))
    for x in [-83, -76, -68, -61, -52, -41, 56, 65, 73, 81]:
        add_pine(scene, x, height=random.randint(16, 34))


def add_pine(scene, x, height):
    outline = [(0, -height), (6, 0), (-6, 0)]
    scene.add(Polygon(outline, x=x, y=97, colour="midnight teal", flat=True, brightness=0.25))
