import random

from ascicle import Scene
from fallen_leaves import add_fallen_leaves
from far_trees import add_far_trees
from ground import add_ground
from leaves import add_falling_leaves
from mountains import make_mountains
from path import make_path
from sky import add_dusk
from tree import make_autumn_tree


def main():
    random.seed("autumn")
    scene = Scene()
    add_dusk(scene)
    scene.add(make_mountains(x=38, y=64))
    add_ground(scene, horizon=62)
    add_far_trees(scene, y=63)
    scene.add(make_path(x=36, y=62))
    add_fallen_leaves(scene, x=-25, y=89, width=84, height=15)
    scene.add(make_autumn_tree(x=-27, y=88, layer=2))
    add_falling_leaves(scene, x=-20, y=42, width=80, height=24, ground_y=88)
    scene.play()


main()
