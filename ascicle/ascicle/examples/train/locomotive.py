import locomotive_drawings as drawings
from ascicle import Ball, Group, Scene, Sprite
from locomotive_wheels import make_wheels

STEEL = ["haze", "soft blue", "pale blue"]


def make_locomotive(x, y, scale=1, layer=0):
    locomotive = Group(x=x, y=y, scale=scale, layer=layer)
    locomotive.add(Ball(x=14.5, y=-1, width=1, height=1, colour="cream", glow=14))
    locomotive.add(Sprite(*drawings.FIRELIGHT, height=11.4, colour=[215], flat=True))
    locomotive.add(Sprite(*drawings.BODY, height=11.4, colour=STEEL))
    locomotive.add(Sprite(*drawings.CAB, height=11.4, colour=["dark red", "red"]))
    locomotive.add(make_wheels())
    return locomotive


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_locomotive(x=0, y=50, scale=3))
    scene.play()
