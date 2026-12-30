import random

from ascicle import Group, Scene, Sprite

LEAF = [r"""
\8/
 8/
 8
""", r"""
b.  88  .d
Y8b.88.d8P
 'Y8888P'
   '88'
    88
    88
"""]


def add_plants(scene):
    for x in [-82, -75, -68, -50, 10, 15, 62, 69, 76, 83]:
        scene.add(make_plant(x, y=95, height=random.randint(20, 55)))


def make_plant(x, y, height, scale=1, layer=0):
    plant = Group(x=x, y=y, scale=scale, layer=layer)
    for leaf_y in range(0, height, 5):
        leaf = Sprite(*LEAF, y=-leaf_y, height=6, colour="dark green", flat=True, brightness=0.3 + leaf_y / 100)
        leaf.every_frame(sway)
        plant.add(leaf)
    return plant


def sway(leaf, scene):
    leaf.x = leaf.y / 12 * scene.wave(seconds=6, delay=leaf.y / 12)


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_plant(x=0, y=85, height=50, scale=1.5))
    scene.play()
