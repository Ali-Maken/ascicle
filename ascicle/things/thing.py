from ascicle.things.mistakes import (
    check_function,
    check_is_inside,
    check_is_new,
    check_is_not_a_scene,
    check_is_not_around,
    check_may_have_colour,
)
from ascicle.tools.mistakes import check_thing
from ascicle.tools.place import find_with_groups, place_inside
from ascicle.tools.tools import Tools


class Thing(Tools):
    still = True
    stays_upright = False
    view = None

    def __init__(self, x, y, layer, scale=1):
        self.x = x
        self.y = y
        self.layer = layer
        self.scale = scale
        self.nearness = 1
        self.depth = 0
        self.angle = 0
        self.flipped = False
        self.group = None
        self.movements = []
        self.running = {}
        self.goals = {}
        self.click_functions = []

    def find_outline(self):
        return []

    def find_parts(self, place):
        return [(self, place)]

    def every_frame(self, function):
        check_function(function)
        self.movements.append(function)

    def on_click(self, function):
        check_function(function)
        self.click_functions.append(function)

    def move(self, scene):
        for function in list(self.movements):
            is_still_wanted = function in self.movements
            if is_still_wanted:
                function(self, scene)

    def click(self, scene):
        for function in list(self.click_functions):
            function(self, scene)


class Group(Thing):
    def __init__(self, x=0, y=0, scale=1, flipped=False, layer=0):
        super().__init__(x, y, layer, scale)
        self.flipped = flipped
        self.things = []

    def __setattr__(self, name, value):
        if name == "colour":
            check_may_have_colour(self)
        super().__setattr__(name, value)

    def add(self, *things):
        for thing in things:
            check_thing(thing, Thing)
            check_is_not_a_scene(thing)
            check_is_new(thing)
            check_is_not_around(thing, find_with_groups(self))
            thing.group = self
            self.things.append(thing)

    def remove(self, thing):
        check_is_inside(thing, self.things)
        self.things.remove(thing)
        thing.group = None

    def find_parts(self, place):
        parts = []
        for thing in sorted(self.things, key=lambda thing: thing.layer):
            parts += thing.find_parts(place_inside(thing, self.find_place_for_parts(place)))
        return parts

    def find_place_for_parts(self, place):
        return place

    def move(self, scene):
        super().move(scene)
        for thing in list(self.things):
            thing.move(scene)
