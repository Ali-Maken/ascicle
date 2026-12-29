import random

from ascicle import Polygon, Scene, slide


def add_hills(scene):
    add_row(scene, y=76, height=32, speed=-0.8, colour="haze", brightness=0.4, letters="..::")
    add_row(scene, y=80, height=26, speed=-1.6, colour="sea blue", brightness=0.4, letters=".:-=")
    add_row(scene, y=81.7, height=18, speed=-3, colour="midnight teal", brightness=0.45, letters=".:;+")


def add_row(scene, y, height, speed, **surface):
    for x in range(-150, 150, 60):
        hill = make_hill(x + random.uniform(-8, 8), y, height * random.uniform(0.7, 1), **surface)
        slide(hill, speed)
        scene.add(hill)


def make_hill(x, y, height, colour, brightness, letters, scale=1, layer=0):
    corners = [(-55, 0), (-38, -0.35), (-20, -0.8), (-4, -1), (12, -0.85), (30, -0.45), (55, 0)]
    slope = [(across, up * height) for across, up in corners]
    return Polygon(
        slope,
        x=x,
        y=y,
        scale=scale,
        layer=layer,
        colour=colour,
        flat=True,
        brightness=brightness,
        letters=letters,
        outline=colour,
    )


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_hill(x=0, y=70, height=30, colour="haze", brightness=0.5, letters=".:-=", scale=1.3))
    scene.play()
