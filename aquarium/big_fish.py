from ascicle import Ball, Group, Polygon, Scene
from swimming import swim


def make_big_fish(x, y, colour, speed, scale=1):
    fish = Group(x=x, y=y, scale=scale)
    fish.add(Polygon([(-7, 0), (-15, -6), (-13, 0), (-15, 6)], colour=colour, flat=True, brightness=0.5))
    fish.add(Ball(width=20, height=11, colour=colour, flat=True, brightness=0.7))
    fish.add(Ball(x=6, y=-1, width=2, height=2, colour="white", flat=True))
    swim(fish, speed)
    return fish


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_big_fish(x=0, y=50, colour="orange", speed=6, scale=3))
    scene.play()
