from dataclasses import dataclass

from ascicle.things.mistakes import (
    check_function,
    check_is_inside,
    check_is_new,
    check_is_not_around,
    check_thing,
)


class Thing:
    still = True

    def __init__(self, x, y, layer, scale=1):
        self.x = x
        self.y = y
        self.layer = layer
        self.scale = scale
        self.group = None
        self.movements = []
        self.click_functions = []

    def every_frame(self, function):
        check_function(function)
        self.movements.append(function)

    def on_click(self, function):
        check_function(function)
        self.click_functions.append(function)

    def move(self, scene):
        for function in list(self.movements):
            function(self, scene)

    def click(self, scene):
        for function in list(self.click_functions):
            function(self, scene)


class Group(Thing):
    def __init__(self, x=0, y=0, scale=1, flipped=False, layer=0):
        super().__init__(x, y, layer, scale)
        self.flipped = flipped
        self.things = []

    def add(self, *things):
        for thing in things:
            check_thing(thing, Thing)
            check_is_new(thing)
            check_is_not_around(thing, find_with_groups(self))
            thing.group = self
            self.things.append(thing)

    def remove(self, thing):
        check_is_inside(thing, self.things)
        self.things.remove(thing)
        thing.group = None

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
        is_visible = place.scale > 0
        if is_group:
            visible_things += find_visible_things(thing.things, place)
        elif is_visible:
            visible_things.append((thing, place))
    return visible_things


def find_place(thing):
    outer_place = find_place(thing.group) if thing.group else Place()
    return place_inside(thing, outer_place)


def move_on_screen(thing, right, down):
    outer_place = find_place(thing.group) if thing.group else Place()
    is_hidden = outer_place.scale == 0
    if is_hidden:
        return

    direction = -1 if outer_place.flipped else 1
    thing.x += direction * right / outer_place.scale
    thing.y += down / outer_place.scale


def find_with_groups(thing):
    found = []
    while thing:
        found.append(thing)
        thing = thing.group
    return found


def place_inside(thing, outer_place):
    direction = -1 if outer_place.flipped else 1
    turns_around = isinstance(thing, Group) and thing.flipped
    return Place(
        x=outer_place.x + thing.x * outer_place.scale * direction,
        y=outer_place.y + thing.y * outer_place.scale,
        scale=outer_place.scale * thing.scale,
        flipped=outer_place.flipped != turns_around,
    )
