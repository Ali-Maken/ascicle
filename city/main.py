from ascicle import Backdrop, Ball, Box, Particles, Scene, Stars
from buildings import add_buildings
from highway import add_bike, add_highway


def main():
    scene = Scene()
    add_night_sky(scene)
    add_buildings(scene)
    add_water(scene)
    add_highway(scene)
    add_bike(scene)
    scene.play()


def add_night_sky(scene):
    moon = Ball(x=48, y=17, width=14, height=14, colour="moonlight", glow=36)
    scene.add(Backdrop(top="midnight blue", bottom="midnight purple", brightness=0.4), Stars(count=90), moon)


def add_water(scene):
    water = Box(y=84, width=400, height=40, colour="midnight blue", flat=True, brightness=0.4)
    moonlight = Particles(x=48, y=76, width=12, height=16, per_second=30, size=1.5, thickness=0.5, colour="moonlight", layer=2)
    scene.add(water, moonlight)


main()
