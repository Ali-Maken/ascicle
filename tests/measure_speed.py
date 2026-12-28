import os
import random
import time

from ascicle import Backdrop, Ball, Box, Group, Scene


def main():
    os.environ["COLUMNS"] = "200"
    os.environ["LINES"] = "60"
    print_average_frame_time("busy city", make_busy_city())


def print_average_frame_time(name, scene):
    scene.to_text(coloured=True)
    frames = 60
    start = time.perf_counter()
    for _ in range(frames):
        scene.move(1 / 15)
        scene.to_text(coloured=True)
    milliseconds = (time.perf_counter() - start) / frames * 1000
    print(f"{name}: {milliseconds:.0f} ms per frame")


def make_busy_city():
    scene = Scene()
    scene.add(Backdrop())
    for number in range(40):
        scene.add(make_building(x=number * 8 - 160))
    for number in range(10):
        scene.add(make_car(x=number * 30 - 150))
    return scene


def make_building(x):
    height = random.randint(40, 80)
    building = Group(x=x, y=100 - height / 2)
    building.add(Box(width=12, height=height, colour="blue"))
    for window in range(20):
        building.add(Box(x=window % 4 * 3 - 4.5, y=window // 4 * 6 - 15, width=2, height=3, colour="yellow"))
    return building


def make_car(x):
    car = Group(x=x, y=88, layer=1)
    car.add(Box(width=22, height=7, colour="red"))
    car.add(Box(y=-6, width=12, height=6, colour="blue"))
    car.add(Ball(x=-7, y=4, width=6, height=6))
    car.add(Ball(x=7, y=4, width=6, height=6))
    car.every_frame(drive)
    return car


def drive(car, scene):
    car.x += 30 * scene.seconds


main()
