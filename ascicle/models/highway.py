from ascicle import Ball, Box, Group, Scene, Sprite, slide


def make_highway(y, scale=1, layer=0):
    highway = Group(y=y, scale=scale, layer=layer)
    add_lamps(highway)
    highway.add(Box(width=400, height=5, colour="dark grey", flat=True, brightness=0.8))
    add_lines(highway)
    return highway


def add_lamps(highway):
    for x in range(-150, 150, 50):
        lamp = Group(x=x, y=-2, scale=0.8)
        lamp.add(Box(y=-7, width=1, height=14, colour="grey", flat=True, brightness=0.5))
        lamp.add(Ball(x=1, y=-14, width=3, height=2, colour="yellow", glow=9))
        slide(lamp, speed=-25)
        highway.add(lamp)


def add_lines(highway):
    for x in range(-150, 150, 15):
        line = Sprite("----", "--------\n        ", x=x, height=1.7, colour="cream", flat=True)
        slide(line, speed=-25)
        highway.add(line)


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_highway(y=65, scale=2))
    scene.play()
