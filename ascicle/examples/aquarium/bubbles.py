import random

from ascicle import Scene, Sprite

BUBBLE = ["o", ".-.\n'-'", """
.-.
( )
'-'
"""]


def add_bubbles(scene):
    for _ in range(12):
        x, y = random.randint(-80, 80), random.randint(0, 100)
        scene.add(make_bubble(x, y, size=random.uniform(2, 3)))


def make_bubble(x, y, size):
    bubble = Sprite(*BUBBLE, x=x, y=y, height=size, colour=[116], flat=True)
    bubble.every_frame(rise)
    return bubble


def rise(bubble, scene):
    bubble.y -= 6 * scene.seconds
    scene.wrap_around(bubble)


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_bubble(x=0, y=50, size=8))
    scene.play()
