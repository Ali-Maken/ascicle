import random

from ascicle import Ball, Scene


def add_seabed(scene):
    add_hills(scene, tallest=80, width=34, colour="sea blue", brightness=0.35)
    add_hills(scene, tallest=44, width=26, colour="midnight teal", brightness=0.3, letters=".,:;/%", grain=0.6)
    add_hills(scene, tallest=18, width=50, colour="cream", brightness=0.3, letters=".,:;'o", grain=0.6)


def add_hills(scene, tallest, width, colour, **surface):
    for x in range(-150, 151, width):
        height = random.uniform(tallest / 2, tallest)
        scene.add(Ball(x=x, y=95, width=width * 1.6, height=height, colour=colour, flat=True, **surface))


if __name__ == "__main__":
    scene = Scene()
    add_seabed(scene)
    scene.play()
