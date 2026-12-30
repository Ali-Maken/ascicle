import math

from ascicle import Backdrop, Drawn, Scene


def add_water(scene):
    def sunbeams(x, y):
        beam = math.sin(x / 9 + y / 11 + scene.time / 5) * math.sin(x / 31 - scene.time / 7)
        return 0.48 - y / 90 + beam * (0.15 - y / 170)

    scene.add(Backdrop(top="midnight blue", bottom="midnight blue", brightness=0.6))
    scene.add(Drawn(sunbeams, y=20, width=300, height=40, colour=[17, 18, 24, 31, 37, 43, 79]))


if __name__ == "__main__":
    scene = Scene()
    add_water(scene)
    scene.play()
