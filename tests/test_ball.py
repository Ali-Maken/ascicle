import os
import unittest
from unittest import mock

from ascicle import Ball, Scene


def print_ball(columns, rows):
    size = {"COLUMNS": str(columns), "LINES": str(rows)}
    with mock.patch.dict(os.environ, size):
        scene = Scene()
    scene.add(Ball(y=50, width=60, height=60))
    return scene.to_text().split("\n")


class BallTest(unittest.TestCase):
    def test_ball_is_round_at_every_terminal_size(self):
        for columns, rows in [(80, 24), (120, 40), (200, 60)]:
            with self.subTest(columns=columns, rows=rows):
                lines = print_ball(columns, rows)
                height = len([line for line in lines if line.strip()])
                width = max(len(line.strip()) for line in lines)
                self.assertAlmostEqual(width, height * 2, delta=3)

    def test_picture_fills_the_terminal(self):
        lines = print_ball(80, 24)
        self.assertEqual(len(lines), 24)
        self.assertEqual({len(line) for line in lines}, {80})

    def test_ball_is_brighter_at_the_upper_left(self):
        dark_to_bright = " .:-=+*#%@"
        lines = print_ball(120, 40)
        upper_left = dark_to_bright.index(lines[14][50])
        lower_right = dark_to_bright.index(lines[26][70])
        self.assertGreater(upper_left, lower_right)
