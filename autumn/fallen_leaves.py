import random

from ascicle import Ball, Scene
from leaves import make_leaf

FADED_COLOURS = [[178], [172], ["orange"], ["brown"], ["red"]]


def add_fallen_leaves(scene, x, y, width, height):
    scene.add(make_carpet(x, y, width, height))
    for _ in range(90):
        leaf_x = x + random.gauss(0, 0.35) * width
        leaf_y = y + random.uniform(-0.5, 0.5) * height
        scene.add(make_leaf(leaf_x, leaf_y, FADED_COLOURS, layer=1))


def make_carpet(x, y, width, height):
    return Ball(
        x=x,
        y=y,
        width=width,
        height=height,
        layer=1,
        colour=["brown"],
        flat=True,
        brightness=0.6,
        letters=".,'~*",
        grain=1,
    )


if __name__ == "__main__":
    scene = Scene()
    add_fallen_leaves(scene, x=0, y=70, width=90, height=20)
    scene.play()
