import random

from ascicle import Ball, Scene


def add_far_trees(scene, y):
    for middle in [-108, -94, -78, -66, -2, 9, 60, 71, 80, 97, 112]:
        for x in [middle - 3, middle, middle + 4]:
            scene.add(make_far_tree(x, y, size=random.uniform(4, 7)))


def make_far_tree(x, y, size, layer=0):
    return Ball(
        x=x,
        y=y - size / 3,
        width=size,
        height=size,
        layer=layer,
        colour=random.choice([[58], [94], "soft red"]),
        flat=True,
        brightness=0.4,
        letters=".:;%",
        grain=0.7,
    )


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_far_tree(x=0, y=60, size=40))
    scene.play()
