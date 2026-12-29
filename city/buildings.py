import itertools
import random

from ascicle import Box, Group, Scene, Sprite, slide


def add_buildings(scene):
    add_row(scene, colours=["haze", [61]], brightness=0.5, tallest=48, speed=-1)
    add_row(scene, colours=[[54], "sea blue"], brightness=0.75, tallest=35, speed=-2)
    add_row(scene, colours=["midnight blue", "midnight purple"], brightness=0.8, tallest=22, speed=-4)


def add_row(scene, colours, brightness, tallest, speed):
    for x in range(-150, 150, 25):
        height = random.randint(tallest // 2, tallest)
        tower = make_tower(x, 73, height, random.choice(colours), brightness * random.uniform(0.7, 1))
        slide(tower, speed)
        scene.add(tower)


def make_tower(x, y, height, colour, brightness):
    width = random.choice([18, 21, 24])
    tower = Group(x=x, y=y, layer=1)
    wall = {"colour": colour, "flat": True, "brightness": brightness, "outline": colour}
    tower.add(Box(y=-height / 2, width=width, height=height, **wall))
    tower.add(Box(y=-height, width=width / 2, height=8, **wall))
    tower.add(Box(y=height / 4, width=width, height=height / 2, colour=colour, flat=True, brightness=brightness / 3))
    add_windows(tower, width, height)
    return tower


def add_windows(tower, width, height):
    light = random.choice(["yellow", "cream", "orange", "white"])
    columns = range(3 - width // 2, width // 2 - 1, 4)
    floors = range(4, height, 5)
    for x, y in itertools.product(columns, floors):
        is_someone_home = random.random() < 0.4
        if is_someone_home:
            tower.add(Sprite("#", x=x, y=-y, height=2.4, colour=light, flat=True))


if __name__ == "__main__":
    scene = Scene()
    tower = make_tower(x=0, y=80, height=40, colour=[54], brightness=0.75)
    tower.scale = 1.5
    scene.add(tower)
    scene.play()
