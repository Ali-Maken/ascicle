import random

from ascicle import Polygon, Scene, slide


def add_woods(scene, y):
    for x in range(-150, 150, 7):
        tree = make_tree(x + random.uniform(-3, 3), y, height=random.uniform(7, 15))
        slide(tree, speed=-6)
        scene.add(tree)


def make_tree(x, y, height, scale=1, layer=0):
    corners = [(-5, 0), (0, -height), (5, 0)]
    return Polygon(
        corners,
        x=x,
        y=y,
        scale=scale,
        layer=layer,
        colour="midnight teal",
        flat=True,
        brightness=random.uniform(0.35, 0.6),
        letters="^",
    )


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_tree(x=0, y=80, height=15, scale=4))
    scene.play()
