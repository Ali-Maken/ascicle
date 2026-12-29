import os
import random
import runpy
import sys
from pathlib import Path
from unittest import mock

from ascicle import Scene

FRAMES = 30


def main():
    scene_file, columns, rows = sys.argv[1:]
    os.environ["COLUMNS"], os.environ["LINES"] = columns, rows
    sys.argv = [scene_file]
    sys.path.insert(0, str(Path(scene_file).parent))
    random.seed(1)
    with mock.patch.object(Scene, "play", print_coloured_frame):
        runpy.run_path(scene_file, run_name="__main__")


def print_coloured_frame(scene):
    for _ in range(FRAMES):
        scene.move(1 / 15)
        text = scene.to_text(coloured=True)
    print(text)


main()
