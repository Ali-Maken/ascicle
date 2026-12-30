import carriage_drawings as drawings
from ascicle import Ball, Group, Scene, Sprite


def make_carriage(x, y, scale=1, layer=0):
    carriage = Group(x=x, y=y, scale=scale, layer=layer)
    carriage.add(Ball(y=2.5, width=18, height=1, colour="orange", flat=True, glow=8))
    carriage.add(Sprite(*drawings.ROOF, height=11.4, colour=[103, 146], flat=True))
    carriage.add(Sprite(*drawings.WALLS, height=11.4, colour=["midnight red", "dark red", "red"]))
    carriage.add(Sprite(*drawings.WINDOWS, height=11.4, colour=[222], flat=True))
    carriage.add(Sprite(*drawings.WHEELS, height=11.4, colour=[244, 250]))
    return carriage


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_carriage(x=0, y=50, scale=3))
    scene.play()
