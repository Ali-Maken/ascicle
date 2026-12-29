import subprocess
import sys
import unittest

from ascicle import Ball, Box, Group, Particles, Polygon, Scene
from tests.helpers import make_scene


class MistakeTest(unittest.TestCase):
    def assert_explained(self, make_mistake, *words):
        with self.assertRaises((ValueError, TypeError)) as caught:
            make_mistake()
        for word in words:
            self.assertIn(word, str(caught.exception))

    def test_misspelled_colour_suggests_the_right_one(self):
        self.assert_explained(lambda: Ball(colour="rde"), 'no colour called "rde"', '"red"')
        self.assert_explained(lambda: Particles(colour="blu"), '"blue"')

    def test_colour_number_needs_a_list(self):
        self.assert_explained(lambda: Ball(colour=196), "[196]")

    def test_backwards_range(self):
        self.assert_explained(lambda: Particles(lifetime=(5, 3)), "lifetime", "(3, 5)")

    def test_list_instead_of_a_range(self):
        self.assert_explained(lambda: Particles(speed_y=[3, 5]), "speed_y", "(3, 5)")

    def test_adding_something_that_is_not_a_thing(self):
        self.assert_explained(lambda: make_scene().add("ball"), "'ball'", "Ball")
        self.assert_explained(lambda: Group().add(None), "None", "return")

    def test_forgetting_to_create_the_thing(self):
        self.assert_explained(lambda: make_scene().add(Ball), "Ball()")

    def test_calling_the_function_instead_of_giving_it(self):
        self.assert_explained(lambda: Ball().every_frame(None), "without brackets")
        self.assert_explained(lambda: Ball().on_click(None), "without brackets")

    def test_polygon_needs_three_points_and_no_width(self):
        self.assert_explained(lambda: Polygon([(0, 0), (5, 5)]), "3 points")
        self.assert_explained(lambda: Polygon([(0, 0), (5, 5), (0, 5)], width=10), "points")

    def test_removing_something_that_is_not_there(self):
        self.assert_explained(lambda: make_scene().remove(Box()), "not in the scene")

    def test_colour_changed_later_is_explained_too(self):
        scene = make_scene()
        ball = Ball(y=50)
        scene.add(ball)
        ball.colour = "gren"
        self.assert_explained(scene.to_text, '"green"')

    def test_mistakes_in_your_functions_show_before_the_screen_opens(self):
        code = """
from ascicle import Ball, Scene

def move(ball, scene):
    ball.x += scene.speed

scene = Scene()
ball = Ball()
ball.every_frame(move)
scene.add(ball)
scene.play()
"""
        result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, stdin=subprocess.DEVNULL)
        self.assertIn("speed", result.stderr)
        self.assertNotIn("\033[?1049h", result.stdout)

    def test_unusable_letters_are_explained(self):
        for letters in ("", [".", "#"]):
            with self.subTest(letters=letters), self.assertRaisesRegex(ValueError, "from dark to bright"):
                Ball(letters=letters)

    def test_playing_without_a_terminal_is_explained(self):
        code = "from ascicle import Scene; Scene().play()"
        result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, stdin=subprocess.DEVNULL)
        self.assertIn("terminal", result.stderr)
        self.assertIn("--frame", result.stderr)
