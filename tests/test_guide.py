import re
import unittest
from pathlib import Path
from unittest import mock

from ascicle import Scene
from ascicle.colours import NAMED_COLOURS

GUIDE = Path(__file__).parent.with_name("README.md").read_text()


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
