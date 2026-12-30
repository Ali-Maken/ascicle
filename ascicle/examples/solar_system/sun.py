from ascicle import Ball, Group, Scene

FLAMES = {"colour": "fire", "flat": True, "grain": 0.5, "letters": ".:;~(){}%#@"}


def make_sun(x, y, scale=1):
    sun = Group(x=x, y=y, scale=scale)
    sun.add(Ball(width=24, height=24, brightness=0.7, glow=30, **FLAMES))
    sun.add(Ball(width=15, height=15, glow=6, **FLAMES))
    return sun


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_sun(x=0, y=50, scale=2))
    scene.play()
