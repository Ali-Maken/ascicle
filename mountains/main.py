import random

from ascicle import Scene
from lake import add_lake, add_shore
from ranges import add_range
from sky import add_birds, add_clouds, add_dawn


def main():
    random.seed("mountains")
    scene = Scene()
    add_dawn(scene)
    add_clouds(scene)
    add_birds(scene)
    add_range(scene, peaks=[30, 27, 21, 25, 20, 26, 22, 28, 20, 24], colour=[96, 132, 138, 174], speed=0)
    add_range(scene, peaks=[8, 12, 33, 20, 14, 27, 14, 25, 40, 24], colour=[60, 61, 103, 146, 189, 224], speed=0)
    add_range(scene, peaks=[12, 18, 14, 19, 14, 10, 18, 7, 13, 6], colour=[17, 54, 60, 61], speed=-0.6)
    add_lake(scene)
    add_shore(scene)
    scene.play()


main()
