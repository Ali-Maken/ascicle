import big_fish_drawings as drawings
from ascicle import Group, Scene, Sprite
from swimming import swim


def make_big_fish(x, y, colour, speed, scale=1):
    fish = Group(x=x, y=y, scale=scale)
    fish.add(Sprite(drawings.SMALL_FINS, drawings.LARGE_FINS, x=-2.5, height=12, colour=colour, brightness=0.6))
    fish.add(Sprite(drawings.SMALL_BODY, drawings.LARGE_BODY, x=-2.5, height=12, colour=colour))
    fish.add(Sprite(drawings.SMALL_STRIPES, drawings.LARGE_STRIPES, x=-2.5, height=12, colour="cream"))
    fish.add(Sprite(drawings.SMALL_EYE, drawings.LARGE_EYE, x=-2.5, height=12, colour="white", flat=True))
    swim(fish, speed)
    return fish


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_big_fish(x=0, y=50, colour="orange", speed=6, scale=2.3))
    scene.play()
