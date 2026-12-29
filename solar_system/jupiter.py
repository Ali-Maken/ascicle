from ascicle import Ball, Scene
from planet import make_planet
from sun import make_sun


def make_jupiter(sun):
    jupiter = make_planet(size=25, colour="cream", sun=sun, letters=".-~=sS8%@")
    for y, width in [(-7, 19), (-1, 24), (6, 20)]:
        jupiter.add(Ball(y=y, width=width, height=3, colour="brown", grain=0.7, lit_by=sun, letters=".-~=szZ%#"))
    return jupiter


if __name__ == "__main__":
    scene = Scene()
    sun = make_sun(x=-60, y=20, scale=0.5)
    jupiter = make_jupiter(sun)
    jupiter.y = 50
    jupiter.scale = 2
    scene.add(sun, jupiter)
    scene.play()
