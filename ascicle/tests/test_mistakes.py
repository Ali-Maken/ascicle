import subprocess
import sys
import unittest

from ascicle import Ball, Box, Canvas, Drawn, Group, Particles, Polygon, Sprite, Text, orbit, slide
from tests.helpers import make_scene, print_things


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

    def test_colours_that_are_not_terminal_numbers(self):
        for colour in ((255, 0, 0), [], [300], [0, 100], ["red", "blue"], None):
            with self.subTest(colour=colour):
                self.assert_explained(lambda: Ball(colour=colour), "from 16 to 255")

    def test_adding_the_same_thing_twice(self):
        scene, group, ball = make_scene(), Group(), Ball()
        scene.add(ball)
        self.assert_explained(lambda: scene.add(ball), "already")
        part = Box()
        group.add(part)
        self.assert_explained(lambda: group.add(part), "already")
        self.assert_explained(lambda: scene.add(part), "already")

    def test_a_removed_thing_can_be_added_again(self):
        scene, group, canvas, ball = make_scene(), Group(), Canvas(), Ball()
        group.add(ball)
        group.remove(ball)
        canvas.add(ball)
        canvas.clear()
        scene.add(ball)
        scene.remove(ball)
        scene.add(ball)
        self.assertEqual(scene.things, [ball])

    def test_a_group_inside_itself(self):
        outer, inner = Group(), Group()
        outer.add(inner)
        self.assert_explained(lambda: outer.add(outer), "inside itself")
        self.assert_explained(lambda: inner.add(outer), "inside itself")

    def test_a_drawn_function_without_return(self):
        self.assert_explained(lambda: print_things(Drawn(lambda x, y: None, y=50)), "return")

    def test_a_range_where_one_number_is_needed(self):
        self.assert_explained(lambda: Particles(sway=(1, 3)), "sway", "one number")

    def test_a_range_without_exactly_two_numbers(self):
        for lifetime in ((3,), (3, 4, 5), ()):
            with self.subTest(lifetime=lifetime):
                self.assert_explained(lambda: Particles(lifetime=lifetime), "lifetime", "two numbers")

    def test_a_wrong_range_while_playing(self):
        snow = Particles(y=50)
        snow.speed_x = (3, 4, 5)
        scene = make_scene()
        scene.add(snow)
        self.assert_explained(lambda: scene.move(1), "speed_x", "two numbers")

    def test_no_letters_while_playing(self):
        for thing in (Ball(y=50), Particles(y=50)):
            thing.letters = ""
            scene = make_scene()
            scene.add(thing)
            with self.subTest(thing=thing):
                self.assert_explained(scene.rehearse, "from dark to bright")

    def test_one_drawing_instead_of_a_list_of_versions(self):
        bird = Sprite("-v-", y=50)
        bird.versions = "-v-"
        self.assert_explained(lambda: print_things(bird), "[drawing]")

    def test_zero_where_it_makes_no_sense(self):
        self.assert_explained(lambda: orbit(Ball(), around=Ball(), width=10, height=10, seconds=0), "seconds")
        self.assert_explained(lambda: slide(Ball(), speed=5, loop=0), "loop")
        self.assert_explained(lambda: make_scene().wave(seconds=0), "seconds")

    def test_letters_that_are_two_wide(self):
        self.assert_explained(lambda: print_things(Text("a 🚀", y=50)), "🚀", "one letter wide")
        self.assert_explained(lambda: Sprite("🚀"), "one letter wide")
        self.assert_explained(lambda: Ball(letters=".🚀"), "one letter wide")

    def test_playing_without_a_terminal_is_explained(self):
        code = "from ascicle import Scene; Scene().play()"
        result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, stdin=subprocess.DEVNULL)
        self.assertIn("terminal", result.stderr)
        self.assertIn("--frame", result.stderr)
