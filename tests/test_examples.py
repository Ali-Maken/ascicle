import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from ascicle import Scene
from ascicle.picture.colours import NAMED_COLOURS
from examples.coffee.cup import make_cup
from tests.helpers import print_things

PROJECT = Path(__file__).parent.parent
GUIDE = (PROJECT / "README.md").read_text()


class ExamplesTest(unittest.TestCase):
    def test_every_example_runs_as_a_file_from_any_folder(self):
        environment = os.environ | {"PYTHONPATH": str(PROJECT)}
        for name in ("street.py", "solar_system.py", "coffee/coffee.py"):
            with self.subTest(example=name), tempfile.TemporaryDirectory() as elsewhere:
                command = [sys.executable, str(PROJECT / "examples" / name), "--frame", "3"]
                result = subprocess.run(command, cwd=elsewhere, env=environment, capture_output=True, text=True)
                self.assertEqual(result.stderr, "")
                self.assertNotEqual(result.stdout.strip(), "")


class CoffeeTest(unittest.TestCase):
    def test_cup_matches_the_original_character_for_character(self):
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
                exec(example, {})
        self.assertEqual(len(pictures), len(examples))
        self.assertTrue(all(picture.strip() for picture in pictures))

    def test_every_colour_is_listed(self):
        for name in NAMED_COLOURS:
            self.assertIn(name, GUIDE)
