import math
import random

from ascicle import Backdrop, Ball, Drawn, Scene
from fish import add_fish
from plants import add_bubbles, add_plants


def main():
    scene = Scene()
    add_water(scene)
    add_seabed(scene)
    add_plants(scene)
    add_bubbles(scene)
    add_fish(scene)
    scene.play()


def add_water(scene):
    def sunbeams(x, y):
        beam = math.sin(x / 9 + y / 11 + scene.time / 5) * math.sin(x / 31 - scene.time / 7)
        return 0.48 - y / 90 + beam * (0.15 - y / 170)

    scene.add(Backdrop(top="midnight blue", bottom="midnight blue", brightness=0.6))
    scene.add(Drawn(sunbeams, y=20, width=scene.right * 2, height=40, colour=[17, 18, 24, 31, 37, 43, 79]))


def add_seabed(scene):
    add_hills(scene, tallest=80, width=34, colour=[24], brightness=0.35)
    add_hills(scene, tallest=44, width=26, colour="midnight teal", brightness=0.2)
    add_hills(scene, tallest=18, width=50, colour="cream", brightness=0.25)


def add_hills(scene, tallest, width, colour, brightness):
    for x in range(-150, 151, width):
        height = random.uniform(tallest / 2, tallest)
        scene.add(Ball(x=x, y=95, width=width * 1.6, height=height, colour=colour, flat=True, brightness=brightness))


main()
