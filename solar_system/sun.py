from ascicle import Ball, Group, Scene


def make_sun(x, y, scale=1):
    sun = Group(x=x, y=y, scale=scale)
    sun.add(Ball(width=24, height=24, colour="fire", flat=True, brightness=0.7, grain=0.3, glow=30))
    sun.add(Ball(width=15, height=15, colour="fire", flat=True, grain=0.3, glow=6))
    return sun


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_sun(x=0, y=50, scale=2))
    scene.play()
