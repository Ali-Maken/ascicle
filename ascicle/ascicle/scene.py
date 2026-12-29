import argparse
import gc
import math
import time

from ascicle.picture.picture import draw_changed_things, find_front_thing, picture_to_text, stack_drawings
from ascicle.picture.view import View
from ascicle.terminal.mouse import Mouse
from ascicle.terminal.screen import (
    add_stop_hint,
    check_terminal,
    clear_last_lines,
    clear_stop_hint,
    full_screen,
    has_input,
    has_room,
    has_terminal,
    measure_window,
    print_if_any,
    print_picture_and_text,
    read_input,
    show_on_screen,
    show_on_small_screen,
    small_screen,
)
from ascicle.things.mistakes import check_is_inside, check_is_new, check_not_zero, check_small_box, check_thing
from ascicle.things.particles import Particles
from ascicle.things.thing import Place, Thing, find_place, find_visible_things, find_with_groups, move_on_screen

FRAME_TIME = 1 / 15


class Scene:
    def __init__(self):
        self.fill_window()
        self.mouse = Mouse()
        self.things = []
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

    def add(self, *things):
        for thing in things:
            check_thing(thing, Thing)
            check_is_new(thing, self.things)
            self.things.append(thing)

    def remove(self, thing):
        check_is_inside(thing, self.things)
        self.things.remove(thing)

    def wrap_around(self, thing, margin=10):
        place = find_place(thing)
        new_x = come_back_inside(place.x, self.left - margin, self.right + margin)
        new_y = come_back_inside(place.y, self.top - margin, self.bottom + margin)
        move_on_screen(thing, new_x - place.x, new_y - place.y)

    def wave(self, seconds=2, delay=0):
        check_not_zero("seconds", seconds)
        return math.sin((self.time - delay) / seconds * 2 * math.pi)

    def play(self):
        frame_number = read_frame_number()
        is_one_frame_wanted = frame_number is not None
        if is_one_frame_wanted:
            self.print_frame(frame_number)
            return

        self.rehearse()
        check_terminal()
        clean_memory_rarely()
        with full_screen():
            self.animate()

    def play_small(self, columns, rows, seconds=None, below=""):
        check_small_box(columns, rows, seconds, below)
        self.fill_small_box(columns, rows)
        frame_number = read_frame_number()
        is_one_frame_wanted = frame_number is not None or not has_terminal()
        if is_one_frame_wanted:
            self.print_frame(frame_number or 1)
            print_if_any(below)
            return

        self.rehearse()
        text = below if seconds else add_stop_hint(below)
        height = self.view.rows + len(text.splitlines())
        if not has_room(self.view.columns, height):
            print_picture_and_text(self.to_text(coloured=True), below)
            return

        self.animate_small(seconds or math.inf, text, height)
        if has_room(self.view.columns, height):
            clear_last_lines(height)
            print_picture_and_text(self.to_text(coloured=True), below)
        elif not seconds:
            clear_stop_hint()

    def fill_small_box(self, columns, rows):
        window_columns, window_rows, letter_shape = measure_window()
        self.fill(min(columns, window_columns), min(rows, max(1, window_rows - 1)), letter_shape)

    def rehearse(self):
        self.move(FRAME_TIME)
        self.to_text()

    def print_frame(self, frame_number):
        for _ in range(frame_number):
            self.move(FRAME_TIME)
        print(self.to_text())

    def animate(self):
        last_time = time.monotonic()
        while True:
            seconds = min(time.monotonic() - last_time, 0.1)
            last_time = time.monotonic()
            self.fit_window()
            self.mouse.read(read_input(), self.view)
            self.move(seconds)
            show_on_screen(self.to_text(coloured=True))
            time.sleep(max(0, last_time + FRAME_TIME - time.monotonic()))

    def animate_small(self, seconds, text, height):
        end = time.monotonic() + seconds
        with small_screen(height):
            while time.monotonic() < end and not has_input():
                next_frame = time.monotonic() + FRAME_TIME
                self.move(FRAME_TIME)
                picture = self.to_text(coloured=True)
                if has_room(self.view.columns, height):
                    show_on_small_screen(picture, text, height)
                time.sleep(max(0, next_frame - time.monotonic()))

    def fit_window(self):
        has_new_size = measure_window() != (self.view.columns, self.view.rows, self.view.letter_shape)
        if has_new_size:
            self.fill_window()

    def move(self, seconds):
        self.seconds = seconds
        self.time += seconds
        self.mouse.things_under = self.find_things_at(self.mouse.x, self.mouse.y)
        self.click_things()
        for thing in list(self.things):
            thing.move(self)
        self.move_particles()

    def find_things_at(self, x, y):
        front_thing = find_front_thing(self.drawings, self.view, x, y)
        things = find_with_groups(front_thing)
        is_still_in_scene = things and things[-1] in self.things
        return things if is_still_in_scene else []

    def click_things(self):
        clicks = self.mouse.clicks
        self.mouse.clicks = []
        for x, y in clicks:
            for thing in self.find_things_at(x, y):
                thing.click(self)

    def move_particles(self):
        for thing, place in find_visible_things(self.things, Place()):
            is_particles = isinstance(thing, Particles)
            if is_particles:
                thing.flow(place, self.pace * self.seconds, self.mouse.path)

    def to_text(self, coloured=False):
        self.drawings = draw_changed_things(self.things, self.view, self.drawings)
        picture = stack_drawings(self.drawings, self.view)
        return picture_to_text(picture, self.view, coloured)


def clean_memory_rarely():
    gc.set_threshold(1_000_000)


def come_back_inside(position, first, last):
    if position > last:
        return position - (last - first)
    if position < first:
        return position + (last - first)
    return position


def read_frame_number():
    parser = argparse.ArgumentParser()
    parser.add_argument("--frame", type=int)
    return parser.parse_args().frame
