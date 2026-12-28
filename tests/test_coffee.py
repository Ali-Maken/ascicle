import os
import unittest
from pathlib import Path
from unittest import mock

from ascicle import Scene
from examples.coffee.cup import make_cup


class CoffeeTest(unittest.TestCase):
    def test_cup_matches_the_original_character_for_character(self):
        with mock.patch.dict(os.environ, {"COLUMNS": "120", "LINES": "40"}):
            scene = Scene()
        scene.add(make_cup())
        original = Path(__file__).with_name("original_cup.txt").read_text()
        self.assertEqual(scene.to_text() + "\n", original)
