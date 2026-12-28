import random

from ascicle import Ball, Group, Polygon, Text, slide


def add_fish(scene):
    for _ in range(28):
        add_small_fish(scene, x=random.gauss(5, 14), y=random.gauss(33, 5), colour=[67], speed=3)
    for colour in ["orange", "yellow", "pink"] * 5:
        x, y = random.randint(-110, 110), random.randint(20, 80)
        add_small_fish(scene, x, y, colour, speed=random.choice([-7, 7]))
    add_big_fish(scene, x=-45, y=62, colour="orange", speed=6)
    add_big_fish(scene, x=38, y=47, colour="yellow", speed=-4)


def add_small_fish(scene, x, y, colour, speed):
    fish = Text("><>", x=x, y=y, colour=colour)
    start_swimming(fish, scene, speed)
    fish.every_frame(turn_small_fish)


def add_big_fish(scene, x, y, colour, speed):
    fish = Group(x=x, y=y)
    fish.add(Polygon([(-7, 0), (-15, -6), (-13, 0), (-15, 6)], colour=colour, flat=True, brightness=0.5))
    fish.add(Ball(width=20, height=11, colour=colour, flat=True, brightness=0.7))
    fish.add(Text("●", x=6, y=-1, colour="white"))
    start_swimming(fish, scene, speed)
    fish.every_frame(turn_big_fish)


def start_swimming(fish, scene, speed):
    fish.calm_speed = abs(speed)
    slide(fish, speed, loop=220)
    fish.every_frame(flee_from_the_mouse)
    scene.add(fish)


def flee_from_the_mouse(fish, scene):
    is_scared = scene.mouse.is_near(fish, distance=22)
    if is_scared:
        away = 1 if fish.x > scene.mouse.x else -1
        fish.speed += 60 * away * scene.seconds
        return

    calm_speed = fish.calm_speed if fish.speed > 0 else -fish.calm_speed
    fish.speed += (calm_speed - fish.speed) * scene.seconds


def turn_small_fish(fish, scene):
    fish.text = "><>" if fish.speed > 0 else "<><"


def turn_big_fish(fish, scene):
    fish.flipped = fish.speed < 0
