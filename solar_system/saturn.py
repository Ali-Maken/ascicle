from ascicle import Ball, Group, Scene, orbit
from planet import make_planet
from sun import make_sun


def make_saturn(sun):
    saturn = make_planet(size=17, colour=[94, 136, 179, 222, 229], sun=sun, letters=".-~=sS8%@")
    add_ring_of_pebbles(saturn, sun)
    return saturn


def add_ring_of_pebbles(saturn, sun):
    middle = Group()
    for number in range(80):
        pebble = Ball(width=3, height=3, colour="cream", lit_by=sun)
        orbit(pebble, around=middle, width=40, height=10, seconds=30, start=number / 80)
        saturn.add(pebble)


if __name__ == "__main__":
    scene = Scene()
    sun = make_sun(x=-60, y=20, scale=0.5)
    saturn = make_saturn(sun)
    saturn.y = 50
    saturn.scale = 2
    scene.add(sun, saturn)
    scene.play()
