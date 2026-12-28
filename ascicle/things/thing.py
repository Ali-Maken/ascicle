import math
from dataclasses import dataclass

from ascicle.things.mistakes import check_function, check_is_inside, check_thing


class Thing:
    still = True

    def __init__(self, x, y, layer, scale=1, flipped=False):
        self.x = x
        self.y = y
        self.layer = layer
        self.scale = scale
        self.flipped = flipped
        self.group = None
        self.movements = []
        self.click_functions = []

    def every_frame(self, function):
        check_function(function)
        self.movements.append(function)

    def on_click(self, function):
        check_function(function)
        self.click_functions.append(function)

    def orbit(self, around, width, height, seconds, start=0):
        usual_scale = self.scale
        self.way_round = start

        def circle(thing, scene):
            thing.way_round += scene.pace * scene.seconds / seconds
            angle = thing.way_round * 2 * math.pi
            nearness = math.sin(angle)
            thing.x = around.x + width / 2 * math.cos(angle)
            thing.y = around.y + height / 2 * nearness
            thing.layer = around.layer + (thing.y - around.y) / 100
            thing.scale = usual_scale * (1 + 0.3 * nearness)

        self.every_frame(circle)

    def bob(self, height=2, seconds=2):
        usual_y = self.y

        def rise_and_fall(thing, scene):
            thing.y = usual_y + height / 2 * math.sin(scene.time / seconds * 2 * math.pi)

        self.every_frame(rise_and_fall)

    def slide(self, speed, loop=300):
        self.speed = speed

        def slide_and_come_back(thing, scene):
            new_x = thing.x + thing.speed * scene.pace * scene.seconds
            thing.x = (new_x + loop / 2) % loop - loop / 2

        self.every_frame(slide_and_come_back)

    def move(self, scene):
        for function in self.movements:
            function(self, scene)

    def click(self, scene):
        for function in self.click_functions:
            function(self, scene)

    def face_the_light(self):
        pass


class Group(Thing):
    def __init__(self, x=0, y=0, scale=1, flipped=False, layer=0):
        super().__init__(x, y, layer, scale, flipped)
        self.things = []

    def add(self, *things):
        for thing in things:
            check_thing(thing, Thing)
            thing.group = self
            self.things.append(thing)

    def remove(self, thing):
        check_is_inside(thing, self.things)
        self.things.remove(thing)

    def move(self, scene):
        super().move(scene)
        for thing in list(self.things):
            thing.move(scene)


@dataclass(frozen=True)
class Place:
    x: float = 0
    y: float = 0
    scale: float = 1
    flipped: bool = False


def find_visible_things(things, outer_place):
    visible_things = []
    for thing in sorted(things, key=lambda thing: thing.layer):
        place = place_inside(thing, outer_place)
        is_group = isinstance(thing, Group)
        if is_group:
            visible_things += find_visible_things(thing.things, place)
        else:
            visible_things.append((thing, place))
    return visible_things


def find_place(thing):
    outer_place = find_place(thing.group) if thing.group else Place()
    return place_inside(thing, outer_place)


def find_with_groups(thing):
    found = []
    while thing:
        found.append(thing)
        thing = thing.group
    return found


def place_inside(thing, outer_place):
    direction = -1 if outer_place.flipped else 1
    return Place(
        x=outer_place.x + thing.x * outer_place.scale * direction,
        y=outer_place.y + thing.y * outer_place.scale,
        scale=outer_place.scale * thing.scale,
        flipped=outer_place.flipped != thing.flipped,
    )
