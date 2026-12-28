import random

from ascicle import Box, Group, Text, slide


def add_buildings(scene):
    add_row(scene, colours=[[60], [61]], brightness=0.5, tallest=38, speed=-1)
    add_row(scene, colours=[[54], [24]], brightness=0.75, tallest=28, speed=-2)
    add_row(scene, colours=[[17], [53]], brightness=0.8, tallest=17, speed=-4)


def add_row(scene, colours, brightness, tallest, speed):
    for x in range(-150, 150, 10):
        height = random.randint(tallest // 2, tallest)
        tower = make_tower(x, height, random.choice(colours), brightness * random.uniform(0.7, 1))
        slide(tower, speed)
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
