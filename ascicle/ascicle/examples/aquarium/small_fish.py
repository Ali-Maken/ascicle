import random

from ascicle import Group, Scene, Sprite
from swimming import swim

SMALL_FISH = ["><>", r"""
\.d88b.
 >8888o>
/'Y88P'
"""]


def add_small_fish(scene):
    for _ in range(28):
        scene.add(make_small_fish(x=random.gauss(5, 14), y=random.gauss(33, 5), colour="soft blue", speed=3))
    for colour in ["orange", "yellow", "pink"] * 5:
        x, y = random.randint(-110, 110), random.randint(20, 80)
        scene.add(make_small_fish(x, y, colour, speed=random.choice([-7, 7])))


def make_small_fish(x, y, colour, speed, scale=1):
    fish = Group(x=x, y=y, scale=scale)
    fish.add(Sprite(*SMALL_FISH, height=2.6, colour=colour, flat=True))
    swim(fish, speed)
    return fish


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_small_fish(x=0, y=50, colour="orange", speed=7, scale=5))
    scene.play()
