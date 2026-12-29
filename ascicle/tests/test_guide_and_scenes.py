import os
import re
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from ascicle import Scene
from ascicle.picture.colours import NAMED_COLOURS
from tests.helpers import print_things

PROJECT = Path(__file__).parent.parent
SCENES = sorted(PROJECT.parent.glob("*/main.py"))
SCENE_AND_MODEL_FILES = sorted([*PROJECT.parent.glob("*/*.py"), *PROJECT.glob("models/*.py")])
PARTS = [file for file in SCENE_AND_MODEL_FILES if '__name__ == "__main__"' in file.read_text()]
GUIDE = (PROJECT / "README.md").read_text()


class ScenesTest(unittest.TestCase):
    def test_every_scene_runs_from_any_folder(self):
        self.assertGreaterEqual(len(SCENES), 3)
        for main in SCENES:
            with self.subTest(scene=main.parent.name):
                self.check_that_it_plays(main)

    def test_every_part_runs_on_its_own(self):
        self.assertGreaterEqual(len(PARTS), 28)
        for part in PARTS:
            with self.subTest(part=f"{part.parent.name}/{part.name}"):
                self.check_that_it_plays(part)

    def check_that_it_plays(self, file):
        environment = os.environ | {"PYTHONPATH": str(PROJECT)}
        command = [sys.executable, str(file), "--frame", "3"]
        with tempfile.TemporaryDirectory() as elsewhere:
            result = subprocess.run(command, cwd=elsewhere, env=environment, capture_output=True, text=True)
        self.assertEqual(result.stderr, "")
        self.assertNotEqual(result.stdout.strip(), "")


class CoffeeTest(unittest.TestCase):
    def test_cup_matches_the_original_character_for_character(self):
        make_cup = runpy.run_path(PROJECT.parent / "coffee_cup" / "cup.py")["make_cup"]
        cup = print_things(make_cup(), columns=120, rows=40)
        original = Path(__file__).with_name("original_cup.txt").read_text()
        self.assertEqual(cup + "\n", original)


class GuideTest(unittest.TestCase):
    def test_every_example_draws_something(self):
        pictures = []

        def play_briefly(scene):
            for _ in range(10):
                scene.move(1 / 15)
            pictures.append(scene.to_text())

        examples = re.findall(r"```python\n(.*?)```", GUIDE, re.DOTALL)
        with mock.patch.object(Scene, "play", play_briefly):
            for example in examples:
                exec(example, {"__name__": "__main__"})
        self.assertEqual(len(pictures), len(examples))
        self.assertTrue(all(picture.strip() for picture in pictures))

    def test_every_colour_is_listed(self):
        for name in NAMED_COLOURS:
            self.assertIn(name, GUIDE)
