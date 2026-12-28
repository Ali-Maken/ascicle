import random

from ascicle import Backdrop, Ball, Box, Group, Particles, Scene, Stars


def main():
    scene = Scene()
    add_night_sky(scene)
    add_towers(scene, colours=[[236]], tallest=75, speed=-1)
    add_towers(scene, colours=[[24], [55], [66], [95]], tallest=60, speed=-2)
    add_towers(scene, colours=[[17], [23], [52], [53]], tallest=40, speed=-4)
    add_water(scene)
    add_highway(scene)
    add_bike(scene)
    scene.play()


def add_night_sky(scene):
    moon = Ball(x=48, y=17, width=14, height=14, colour="moonlight", glow=36)
    scene.add(Backdrop(top="midnight blue", bottom="midnight purple", brightness=0.3), Stars(count=90), moon)


def add_towers(scene, colours, tallest, speed):
    for x in range(-150, 150, 12):
        tower = make_tower(x, random.randint(tallest // 3, tallest), random.choice(colours))
        tower.slide(speed)
        scene.add(tower)


def make_tower(x, height, colour):
    width = random.choice([14, 18, 24])
    tower = Group(x=x, y=66, scale=0.55, layer=1)
    tower.add(Box(y=-height / 2, width=width, height=height, colour=colour, flat=True, brightness=0.8))
    tower.add(Box(y=-height, width=width / 2, height=8, colour=colour, flat=True, brightness=0.8))
    light = random.choice(["yellow", "cream", "orange", "white"])
    for number in range(height // 3):
        window_x, window_y = random.randint(2 - width // 2, width // 2 - 2), random.randint(3, height)
        tower.add(Box(x=window_x, y=-window_y, width=1.5, height=2.5, colour=light, flat=True, brightness=0.8))
    tower.add(Box(y=height / 4, width=3, height=height / 2, colour=light, flat=True, brightness=0.35))
    return tower


def add_water(scene):
    water = Box(y=85, width=400, height=38, colour="midnight blue", flat=True, brightness=0.45)
    moonlight = Particles(x=48, y=76, width=14, height=16, per_second=40, lifetime=1, size=1.5, colour="white", layer=2)
    scene.add(water, moonlight)


def add_highway(scene):
    road = Box(y=92, width=400, height=4, colour="dark grey", flat=True, brightness=0.7, layer=4)
    edge = Box(y=90, width=400, height=1, colour="grey", flat=True, brightness=0.5, layer=4)
    scene.add(road, edge)
    for x in range(-150, 150, 50):
        lamp = Group(x=x, y=90, layer=3)
        lamp.add(Box(y=-6, width=1, height=12, colour="grey", flat=True, brightness=0.5))
        lamp.add(Ball(x=1, y=-12, width=3, height=2, colour="yellow", glow=8))
        lamp.add(Box(y=8, width=5, height=14, colour="midnight grey", flat=True))
        lamp.slide(speed=-25)
        scene.add(lamp)


def add_bike(scene):
    bike = Group(x=-20, y=89, layer=5)
    front_wheel = Ball(x=3.5, y=-1, width=2.5, height=3, colour="white", flat=True, brightness=0.6)
    back_wheel = Ball(x=-3.5, y=-1, width=2.5, height=3, colour="white", flat=True, brightness=0.6)
    body = Box(y=-2.5, width=7, height=1.6, colour="red", flat=True)
    rider = Box(x=-1, y=-5, width=2, height=3.4, colour="cream", flat=True)
    headlight = Ball(x=4.5, y=-3, width=1, height=1, colour="cream", glow=7)
    tail_light = Particles(x=-4.5, y=-2.5, per_second=60, lifetime=0.5, speed_x=-20, size=1, thickness=2, colour="red")
    bike.add(tail_light, front_wheel, back_wheel, body, rider, headlight)
    bike.every_frame(speed_up_while_the_mouse_is_held)
    scene.add(bike)


def speed_up_while_the_mouse_is_held(bike, scene):
    if scene.mouse.is_down:
        scene.pace = min(3, scene.pace + 2 * scene.seconds)
    else:
        scene.pace = max(1, scene.pace - scene.seconds)


main()
