import math

from ascicle import Ball, Group, Scene

PROTONS = [(-9, -10), (13, -3), (-14, 5), (6, 12), (1, 0)]
NEUTRONS = [(5, -13), (-3, 13), (-17, -3), (14, 6)]


def make_atom(x=0, y=50, scale=1):
    atom = Group(x=x, y=y, scale=scale)
    atom.add(make_electron_cloud())
    add_balls(atom, PROTONS, colour="red")
    add_balls(atom, NEUTRONS, colour="blue")
    for number in range(3):
        tilt = math.radians(90 + number * 60)
        add_path(atom, tilt)
        atom.add(make_electron(tilt, start=number / 3))
    return atom


def make_electron_cloud():
    return Ball(width=88, height=88, colour="soft blue", brightness=0.3, glow=1, letters=".:-=", grain=0.5, layer=-5)


def add_balls(atom, places, colour):
    for x, y in places:
        atom.add(Ball(x=x, y=y, width=20, height=20, colour=colour, layer=x / 100))


def add_path(atom, tilt):
    for number in range(60):
        x, y, nearness = find_place_on_path(number / 60, tilt)
        light = 0.6 + 0.2 * nearness
        atom.add(Ball(x=x, y=y, width=2, height=2, colour="haze", flat=True, brightness=light, layer=-3))


def make_electron(tilt, start):
    def go_round(electron, scene):
        way_round = start + scene.time / 3
        electron.x, electron.y, nearness = find_place_on_path(way_round, tilt)
        electron.layer = 2 * nearness
        electron.scale = 1 + 0.25 * nearness

    electron = Ball(width=10, height=10, colour="yellow", glow=6)
    electron.every_frame(go_round)
    return electron


def find_place_on_path(way_round, tilt):
    angle = way_round * 2 * math.pi
    along = 47 * math.cos(angle)
    across = 15 * math.sin(angle)
    x = along * math.cos(tilt) - across * math.sin(tilt)
    y = along * math.sin(tilt) + across * math.cos(tilt)
    nearness = math.sin(angle)
    return x, y, nearness


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_atom())
    scene.play()
