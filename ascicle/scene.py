import argparse
import shutil
import time

from ascicle.picture import draw_picture, picture_to_text
from ascicle.terminal import full_screen, show_on_screen
from ascicle.view import View

FRAME_TIME = 1 / 15


class Scene:
    def __init__(self):
        columns, rows = shutil.get_terminal_size()
        self.view = View(columns, rows)
        self.things = []

    def add(self, thing):
        self.things.append(thing)

    def play(self):
        frame_number = read_frame_number()
        if frame_number is not None:
            print(self.to_text())
            return

        with full_screen():
            self.animate()

    def animate(self):
        while True:
            start = time.monotonic()
            show_on_screen(self.to_text(coloured=True))
            time.sleep(max(0, start + FRAME_TIME - time.monotonic()))

    def to_text(self, coloured=False):
        picture = draw_picture(self.things, self.view)
        return picture_to_text(picture, self.view, coloured)


def read_frame_number():
    parser = argparse.ArgumentParser()
    parser.add_argument("--frame", type=int)
    return parser.parse_args().frame
