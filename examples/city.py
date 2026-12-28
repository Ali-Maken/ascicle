import random

from ascicle import Backdrop, Ball, Box, Group, Scene, Stars, Text


def main():
    scene = Scene()
    add_night_sky(scene)
    add_far_towers(scene)
    add_middle_towers(scene)
    add_near_towers(scene)
    add_road(scene)
    add_cars(scene, y=94, speed=-22)
    add_cars(scene, y=98, speed=8)
    scene.play()


def add_night_sky(scene):
    moon = Ball(x=48, y=18, width=14, height=14, colour="moonlight", glow=36)
    scene.add(Backdrop(top="midnight blue", bottom="midnight purple", brightness=0.3), Stars(count=90), moon)


def add_far_towers(scene):
    for x in range(-150, 150, 12):
        tower = make_tower(x, tallest=66, colour=[236])
        tower.slide(speed=-2)
        scene.add(tower)


def add_middle_towers(scene):
    for x in range(-150, 150, 12):
        tower = make_tower(x, tallest=64, colour=random.choice([[24], [55], [66], [95]]))
        add_windows(tower, random.choice(["brown", "orange", "grey"]))
        roof_light = Ball(y=-tower.height - 5, width=1.5, height=2, colour="red", glow=8)
        roof_light.blink(seconds=2)
        tower.add(roof_light)
        tower.slide(speed=-5)
        scene.add(tower)


def add_near_towers(scene):
    for x in range(-150, 150, 20):
        paint = random.choice(["blue", "teal", "red", "purple"])
        tower = make_tower(x, tallest=46, colour=f"midnight {paint}")
        add_windows(tower, random.choice(["yellow", "cream", "orange", "white"]))
        if x in (-30, 70):
            sign = Box(y=-tower.height - 4, width=16, height=6, colour=[125], flat=True, glow=12)
            tower.add(sign, Text("H O T E L", y=-tower.height - 4, colour="white"))
        tower.slide(speed=-10)
        scene.add(tower)


def make_tower(x, tallest, colour):
    tower = Group(x=x, y=91, scale=0.75)
    tower.width = random.choice([12, 16, 20])
    tower.height = random.randint(tallest // 2, tallest)
    walls = Box(y=-tower.height / 2, width=tower.width, height=tower.height, colour=colour, flat=True)
    roof = Box(y=-tower.height, width=random.choice([3, 6, 9]), height=8, colour=colour, flat=True)
    walls.brightness = roof.brightness = 0.8
    tower.add(walls, roof)
    return tower


def add_windows(tower, colour):
    for x in range(4 - tower.width // 2, tower.width // 2 - 2, random.choice([3, 4, 5])):
        for y in range(6, tower.height, 6):
            tower.add(Box(x=x, y=-y, width=1.5, height=2.5, colour=random.choice([colour, colour, "black"]), flat=True))


def add_road(scene):
    road = Box(y=96, width=400, height=10, colour="midnight grey", flat=True)
    road.every_frame(stop_the_city_under_the_mouse)
    scene.add(road)
    for x in range(-150, 150, 15):
        street_light = Ball(x=x, y=90, width=1.2, height=2, colour="yellow", glow=6)
        street_light.slide(speed=-10)
        scene.add(street_light)


def stop_the_city_under_the_mouse(road, scene):
    if scene.mouse.y > 89:
        scene.pace = max(0, scene.pace - scene.seconds)
    else:
        scene.pace = min(1, scene.pace + scene.seconds)


def add_cars(scene, y, speed):
    for x in range(-150, 150, 30):
        car = Group(x=x + random.randint(-8, 8), y=y, scale=0.7, flipped=speed < 0)
        body = Box(width=8, height=3, colour=random.choice(["blue", "red", "teal", "orange"]), flat=True)
        cabin = Box(y=-2.5, width=5, height=2, colour="white", flat=True, brightness=0.5)
        headlight = Ball(x=4, width=1.5, height=2, colour="cream", glow=7)
        tail_light = Ball(x=-4, width=1.5, height=2, colour="red", glow=4)
        car.add(body, cabin, headlight, tail_light)
        car.slide(speed)
        scene.add(car)


main()
