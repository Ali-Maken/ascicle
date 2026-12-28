import random

from ascicle import Backdrop, Ball, Box, Group, Particles, Scene, Stars, Text


def main():
    scene = Scene()
    add_night_sky(scene)
    add_towers(scene, colours=[[60], [61]], brightness=0.5, tallest=38, speed=-1)
    add_towers(scene, colours=[[54], [24]], brightness=0.75, tallest=28, speed=-2)
    add_towers(scene, colours=[[17], [53]], brightness=0.8, tallest=17, speed=-4)
    add_water(scene)
    add_highway(scene)
    add_bike(scene)
    scene.play()


def add_night_sky(scene):
    moon = Ball(x=48, y=17, width=14, height=14, colour="moonlight", glow=36)
    scene.add(Backdrop(top="midnight blue", bottom="midnight purple", brightness=0.4), Stars(count=90), moon)


def add_towers(scene, colours, brightness, tallest, speed):
    for x in range(-150, 150, 10):
        height = random.randint(tallest // 2, tallest)
        tower = make_tower(x, height, random.choice(colours), brightness * random.uniform(0.7, 1))
        tower.slide(speed)
        scene.add(tower)


def make_tower(x, height, colour, brightness):
    width = random.choice([7, 9, 11])
    tower = Group(x=x, y=64, layer=1)
    tower.add(Box(y=-height / 2, width=width, height=height, colour=colour, flat=True, brightness=brightness))
    tower.add(Box(y=-height, width=width / 2, height=5, colour=colour, flat=True, brightness=brightness))
    tower.add(Box(y=height / 4, width=width, height=height / 2, colour=colour, flat=True, brightness=brightness / 3))
    add_windows(tower, width, height)
    return tower


def add_windows(tower, width, height):
    light = random.choice(["yellow", "cream", "orange", "white"])
    for x in range(2 - width // 2, width // 2, 2):
        for y in range(3, height, 4):
            is_someone_home = random.random() < 0.4
            if is_someone_home:
                tower.add(Text("▪", x=x, y=-y, colour=light))


def add_water(scene):
    water = Box(y=84, width=400, height=40, colour="midnight blue", flat=True, brightness=0.4)
    moonlight = Particles(x=48, y=76, width=12, height=16, per_second=30, size=1.5, thickness=0.5, colour="moonlight", layer=2)
    scene.add(water, moonlight)


def add_highway(scene):
    road = Box(y=93, width=400, height=7, colour="dark grey", flat=True, brightness=0.8, layer=4)
    scene.add(road)
    for x in range(-150, 150, 15):
        line = Text("----", x=x, y=93, colour="cream", layer=4)
        line.slide(speed=-25)
        scene.add(line)
    for x in range(-150, 150, 50):
        lamp = Group(x=x, y=90, layer=3)
        lamp.add(Box(y=-7, width=1, height=14, colour="grey", flat=True, brightness=0.5))
        lamp.add(Ball(x=1, y=-14, width=3, height=2, colour="yellow", glow=9))
        lamp.slide(speed=-25)
        scene.add(lamp)


def add_bike(scene):
    bike = Group(x=-20, y=88, layer=5)
    rider = Text("    O     \n   /|_    \n          ", colour="cream")
    cruiser = Text("          \n ,_   _\\_ \n(O)===-(O)", colour="red")
    headlight = Ball(x=6, width=1, height=1, colour="cream", glow=7)
    tail_light = Particles(x=-5.5, y=1, per_second=30, lifetime=0.5, speed_x=-20, size=1, colour="red")
    bike.add(tail_light, headlight, cruiser, rider)
    bike.every_frame(speed_up_while_the_mouse_is_held)
    scene.add(bike)


def speed_up_while_the_mouse_is_held(bike, scene):
    if scene.mouse.is_down:
        scene.pace = min(3, scene.pace + 2 * scene.seconds)
    else:
        scene.pace = max(1, scene.pace - scene.seconds)


main()
