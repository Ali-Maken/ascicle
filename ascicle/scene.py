import math
from dataclasses import replace

from ascicle.drawing.picture import draw_changed_parts, find_front_thing, picture_to_text, stack_drawings
from ascicle.drawing.view import View
from ascicle.terminal.mouse import Mouse
from ascicle.terminal.playing import check_small_box, play_between_lines, play_in_window
from ascicle.terminal.screen import measure_window
from ascicle.things.particles import Particles
from ascicle.things.thing import Group
from ascicle.tools.mistakes import check_not_zero
from ascicle.tools.place import find_own_step, find_place, find_visible_parts, find_with_groups, turn_point


class Scene(Group):
    def __init__(self):
        super().__init__(y=50)
        self.fill_window()
        self.mouse = Mouse()
        self.seconds = 0
        self.time = 0
        self.pace = 1

    def fill_window(self):
        self.fill(*measure_window())

    def fill(self, columns, rows, letter_shape):
        self.view = View(columns, rows, letter_shape)
        self.left = self.view.x_of(-0.5)
        self.right = self.view.x_of(columns - 0.5)
        self.top = self.view.y_of(-0.5)
        self.bottom = self.view.y_of(rows - 0.5)
        self.drawings = {}

    def find_place_for_parts(self, place):
        right, down = turn_point(0, -50 * place.scale, place.angle)
        return replace(place, x=place.x + right, y=place.y + down)

    def wrap_around(self, thing, margin=10):
        place = find_place(thing)
        new_x = come_back_inside(place.x, self.left - margin, self.right + margin)
        new_y = come_back_inside(place.y, self.top - margin, self.bottom + margin)
        own_right, own_down = find_own_step(thing, new_x - place.x, new_y - place.y)
        thing.x += own_right
        thing.y += own_down

    def wave(self, seconds=2, delay=0):
        check_not_zero("seconds", seconds)
        return math.sin((self.time - delay) / seconds * 2 * math.pi)

    def play(self):
        play_in_window(self)

    def play_small(self, columns, rows, seconds=None, below=""):
        check_small_box(columns, rows, seconds, below)
        self.fill_small_box(columns, rows)
        play_between_lines(self, seconds, below)

    def fill_small_box(self, columns, rows):
        window_columns, window_rows, letter_shape = measure_window()
        self.fill(min(columns, window_columns), min(rows, max(1, window_rows - 1)), letter_shape)

    def fit_window(self):
        has_new_size = measure_window() != (self.view.columns, self.view.rows, self.view.letter_shape)
        if has_new_size:
            self.fill_window()

    def move(self, seconds):
        self.seconds = seconds
        self.time += seconds
        self.mouse.things_under = self.find_things_at(self.mouse.x, self.mouse.y)
        self.click_things()
        super().move(self)
        self.move_particles()

    def find_things_at(self, x, y):
        front_thing = find_front_thing(self.drawings, self.view, x, y)
        things = find_with_groups(front_thing)
        is_still_in_scene = things and things[-1] is self
        return things if is_still_in_scene else []

    def click_things(self):
        clicks = self.mouse.clicks
        self.mouse.clicks = []
        for x, y in clicks:
            for thing in self.find_things_at(x, y):
                thing.click(self)

    def move_particles(self):
        for thing, place in find_visible_parts(self):
            is_particles = isinstance(thing, Particles)
            if is_particles:
                thing.flow(place, self.pace * self.seconds, self.mouse.path)

    def to_text(self, coloured=False):
        self.drawings = draw_changed_parts(find_visible_parts(self), self.view, self.drawings)
        picture = stack_drawings(self.drawings, self.view)
        return picture_to_text(picture, self.view, coloured)


def come_back_inside(position, first, last):
    if position > last:
        return position - (last - first)
    if position < first:
        return position + (last - first)
    return position
