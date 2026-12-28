import argparse
import shutil

from ascicle.picture import draw_picture, picture_to_text
from ascicle.view import View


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

    def to_text(self):
        picture = draw_picture(self.things, self.view)
        return picture_to_text(picture, self.view)


def read_frame_number():
    parser = argparse.ArgumentParser()
    parser.add_argument("--frame", type=int)
    return parser.parse_args().frame
