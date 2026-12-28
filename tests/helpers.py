import os
from unittest import mock

from ascicle import Scene


def make_scene(columns=80, rows=24):
    with mock.patch.dict(os.environ, {"COLUMNS": str(columns), "LINES": str(rows)}):
        return Scene()


def print_things(*things, columns=80, rows=24):
    scene = make_scene(columns, rows)
    for thing in things:
        scene.add(thing)
    return scene.to_text()
