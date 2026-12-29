import unittest
from unittest import mock

from ascicle import Ball, Sprite
from ascicle.picture.view import View
from ascicle.terminal.screen import find_letter_shape
from tests.helpers import make_scene


def measure(thing, letter_shape):
    scene = make_scene(columns=200, rows=60)
    scene.view = View(200, 60, letter_shape)
    scene.add(thing)
    lines = [line.strip() for line in scene.to_text().split("\n") if line.strip()]
    width = max(len(line) for line in lines)
    height = len(lines) * letter_shape
    return width, height


class LetterShapeTest(unittest.TestCase):
    def test_a_ball_is_round_whatever_the_shape_of_a_letter(self):
        for letter_shape in (1.6, 2, 2.17):
            with self.subTest(letter_shape=letter_shape):
                width, height = measure(Ball(y=50, width=60, height=60), letter_shape)
                self.assertAlmostEqual(width / height, 1, delta=0.08)

    def test_a_sprite_keeps_its_shape_too(self):
        square = "\n".join(["#" * 40] * 20)
        for letter_shape in (1.6, 2, 2.17):
            with self.subTest(letter_shape=letter_shape):
                width, height = measure(Sprite(square, y=50, height=60), letter_shape)
                self.assertAlmostEqual(width / height, 1, delta=0.05)

    def test_the_mouse_finds_the_same_place_again(self):
        view = View(200, 60, letter_shape=1.6)
        self.assertEqual(view.column_of(view.x_of(150)), 150)

    def test_the_shape_comes_from_the_pixels_of_the_window(self):
        with mock.patch("ascicle.terminal.screen.read_window", return_value=(150, 426, 2984, 1802)):
            self.assertEqual(find_letter_shape(columns=426, rows=150), 1.72)

    def test_missing_or_impossible_pixels_are_ignored(self):
        for pixels in [(0, 0), (2984, 100), (10, 1802)]:
            with self.subTest(pixels=pixels):
                with mock.patch("ascicle.terminal.screen.read_window", return_value=(150, 426, *pixels)):
                    self.assertEqual(find_letter_shape(columns=426, rows=150), 2)

    def test_a_chosen_size_that_is_not_the_window_uses_the_usual_shape(self):
        with mock.patch("ascicle.terminal.screen.read_window", return_value=(150, 426, 2984, 1802)):
            self.assertEqual(find_letter_shape(columns=200, rows=60), 2)
