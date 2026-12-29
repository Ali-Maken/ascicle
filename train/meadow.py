import random

from ascicle import Box, Scene, Sprite, slide

GRASSES = [(",;,", ".\\|/."), ("\\|/", "\\\\|//"), (",.;:;.,", ".,:;|;:;:,."), (";:;", ",;|;:,")]


def add_meadow(scene, y):
    height = 102 - y
    scene.add(Box(y=y + height / 2, width=300, height=height, colour=[23], flat=True, brightness=0.35, letters="..,"))
    for _ in range(70):
        distance = random.uniform(2.5, height)
        grass = make_grass(x=random.uniform(-150, 150), y=y + distance, scale=0.8 + distance / 40)
        slide(grass, speed=-25 - distance)
        scene.add(grass)


def make_grass(x, y, scale=1, layer=0):
    small, large = random.choice(GRASSES)
    return Sprite(small, large, x=x, y=y, scale=scale, height=2, colour=[23], layer=layer)


if __name__ == "__main__":
    scene = Scene()
    add_meadow(scene, y=50)
    scene.play()
