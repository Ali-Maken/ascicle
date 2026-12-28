import math

from ascicle import Backdrop, Ball, Box, Group, Scene


def main():
    scene = Scene()
    scene.add(Backdrop(top="navy", bottom="purple"))
    scene.add(Box(y=60, width=30, height=60, colour="cream"))
    scene.add(make_moon())
    add_cars(scene)
    scene.play()


def make_moon():
    moon = Ball(y=40, width=20, height=20, colour="orange")
    moon.every_frame(circle_the_building)
    return moon


def circle_the_building(moon, scene):
    moon.x = 40 * math.cos(scene.time)
    is_in_front = math.sin(scene.time) > 0
    moon.layer = 1 if is_in_front else -1


def add_cars(scene):
    for x in range(-90, 90, 45):
        scene.add(make_car(x))


def make_car(x):
    car = Group(x=x, y=88, layer=2)
    car.add(Box(width=22, height=7, colour="red"))
    car.add(Box(x=-2, y=-6, width=12, height=6, colour="blue"))
    car.add(Ball(x=-7, y=4, width=6, height=6, colour="grey"))
    car.add(Ball(x=7, y=4, width=6, height=6, colour="grey"))
    car.every_frame(drive)
    return car


def drive(car, scene):
    car.x += 30 * scene.seconds
    has_left_screen = car.x > scene.right + 15
    if has_left_screen:
        car.x = scene.left - 15


main()
