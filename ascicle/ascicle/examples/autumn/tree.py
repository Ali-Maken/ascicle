import random

import tree_drawings as drawings
from ascicle import Group, Polygon, Scene, Sprite

DARK_RED = [["red"], ["dark red"], "midnight red"]
RED = [["orange"], ["brown"], ["dark red"]]
ORANGE = [[208], ["orange"], ["brown"]]
GOLD = [["yellow"], [214], [172]]


def make_autumn_tree(x, y, scale=1, layer=0):
    tree = Group(x=x, y=y, scale=scale, layer=layer)
    add_leaves(tree, DARK_RED, places=[(-16, -56), (14, -58), (0, -48), (-24, -44), (26, -46), (4, -65), (-13, -62)])
    add_wood(tree)
    add_leaves(tree, RED, places=[(35, -42), (22, -36), (28, -56), (6, -46), (-14, -42)])
    add_leaves(tree, ORANGE, places=[(-26, -38), (15, -69), (14, -55), (-37, -44), (-8, -56)])
    add_leaves(tree, GOLD, places=[(-3, -73), (-20, -67), (-30, -54), (1, -63)])
    return tree


def add_wood(tree):
    trunk = [(-10, 0), (-5, -4), (-4, -20), (-3, -44), (2, -44), (4, -20), (6, -4), (11, 0)]
    shade = [(2, 0), (1, -20), (0, -44), (2, -44), (4, -20), (6, -4), (11, 0)]
    low_branch = [(-3, -19), (-14, -30), (-28, -38), (-28, -40), (-13, -34), (-3, -27)]
    high_branch = [(2, -22), (12, -32), (20, -44), (22, -44), (15, -30), (3, -17)]
    for corners in [low_branch, high_branch, trunk]:
        tree.add(make_bark(corners, colour=[137]))
    tree.add(make_bark(shade, colour="soft red"))


def make_bark(corners, colour):
    return Polygon(corners, colour=colour, flat=True, brightness=0.7, letters="!|)({%", grain=0.6)


def add_leaves(tree, colours, places):
    for x, y in places:
        tree.add(make_leafy_clump(x, y, colours))


def make_leafy_clump(x, y, colours):
    light, middle, shade = colours
    clump = Group(x=x, y=y, scale=random.uniform(0.95, 1.15), flipped=random.random() < 0.5)
    clump.home_x = x
    clump.add(Sprite(drawings.SMALL_LIGHT, drawings.LARGE_LIGHT, height=17, colour=light, flat=True))
    clump.add(Sprite(drawings.SMALL_MIDDLE, drawings.LARGE_MIDDLE, height=17, colour=middle, flat=True))
    clump.add(Sprite(drawings.SMALL_SHADE, drawings.LARGE_SHADE, height=17, colour=shade, flat=True))
    clump.every_frame(sway)
    return clump


def sway(clump, scene):
    clump.x = clump.home_x + 0.7 * scene.wave(seconds=6, delay=clump.home_x / 30)


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_autumn_tree(x=0, y=92, scale=1.1))
    scene.play()
