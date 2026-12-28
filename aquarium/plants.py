import random

from ascicle import Ball, Group, Text


def add_plants(scene):
    for x in [-82, -75, -68, -50, 10, 15, 62, 69, 76, 83]:
        plant = Group(x=x, y=95)
        for height in range(0, random.randint(20, 55), 5):
            leaf = Ball(y=-height, width=5, height=8, colour="dark green", flat=True, brightness=0.3 + height / 100)
            leaf.every_frame(sway)
            plant.add(leaf)
        scene.add(plant)


def sway(leaf, scene):
    leaf.x = leaf.y / 12 * scene.wave(seconds=6, delay=leaf.y / 12)


def add_bubbles(scene):
    for _ in range(12):
        bubble = Text(random.choice("o°"), x=random.randint(-80, 80), y=random.randint(0, 100), colour=[116])
        bubble.every_frame(rise)
        scene.add(bubble)


def rise(bubble, scene):
    bubble.y -= 6 * scene.seconds
    scene.wrap_around(bubble)
