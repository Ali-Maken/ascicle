import random

from ascicle import Box, Polygon, Scene


def add_shore(scene):
    scene.add(Box(y=64, width=300, height=3, colour="black", flat=True, brightness=0.3, layer=1))
    for x in [-82, -75, -67, -58, 66, 74, 82]:
        scene.add(make_pine(x, y=101, height=random.randint(16, 32), layer=2))


def make_pine(x, y, height, scale=1, layer=0):
    corners = [(0, -height), (6, 0), (-6, 0)]
    return Polygon(
        corners,
        x=x,
        y=y,
        scale=scale,
        layer=layer,
        colour="midnight teal",
        flat=True,
        brightness=0.4,
        letters="!|^A",
        grain=0.6,
    )


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_pine(x=0, y=90, height=32, scale=2.5))
    scene.play()
