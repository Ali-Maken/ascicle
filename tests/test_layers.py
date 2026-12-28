import os
import unittest
from unittest import mock

from ascicle import Backdrop, Ball, Box, Scene

RED = [196]
BLUE = [21]


def make_scene():
    with mock.patch.dict(os.environ, {"COLUMNS": "80", "LINES": "24"}):
        return Scene()


class LayerTest(unittest.TestCase):
    def test_last_added_is_in_front_on_the_same_layer(self):
        scene = make_scene()
        scene.add(Box(y=50, width=20, height=20, colour=RED))
        scene.add(Box(y=50, width=20, height=20, colour=BLUE))
        text = scene.to_text(coloured=True)
        self.assertIn("38;5;21m", text)
        self.assertNotIn("38;5;196m", text)

    def test_higher_layer_is_in_front(self):
        scene = make_scene()
        scene.add(Box(y=50, width=20, height=20, colour=RED, layer=1))
        scene.add(Box(y=50, width=20, height=20, colour=BLUE))
        text = scene.to_text(coloured=True)
        self.assertIn("38;5;196m", text)
        self.assertNotIn("38;5;21m", text)

    def test_every_frame_can_change_the_layer(self):
        def come_to_front(box, scene):
            box.layer = 1

        scene = make_scene()
        red_box = Box(y=50, width=20, height=20, colour=RED)
        red_box.every_frame(come_to_front)
        scene.add(red_box)
        scene.add(Box(y=50, width=20, height=20, colour=BLUE))
        scene.move(0.1)
        self.assertNotIn("38;5;21m", scene.to_text(coloured=True))

    def test_removed_thing_disappears(self):
        scene = make_scene()
        ball = Ball(y=50)
        scene.add(ball)
        scene.remove(ball)
        self.assertEqual(scene.to_text().strip(), "")


    def test_sky_beside_a_bright_edge_keeps_its_own_dark_colour(self):
        dark_to_bright_blue = [17, 18, 19, 20, 21]
        for height in range(50, 60):
            with self.subTest(height=height):
                scene = make_scene()
                scene.add(Backdrop(top=dark_to_bright_blue, bottom=dark_to_bright_blue, brightness=0.15))
                scene.add(Box(y=50, width=60, height=height, colour=RED))
                self.assertNotIn("38;5;18m", scene.to_text(coloured=True))


class MovementTest(unittest.TestCase):
    def test_every_frame_moves_a_thing_by_the_time_passed(self):
        def drive(ball, scene):
            ball.x += 30 * scene.seconds

        scene = make_scene()
        ball = Ball(y=50)
        ball.every_frame(drive)
        scene.add(ball)
        scene.move(0.1)
        scene.move(0.1)
        self.assertAlmostEqual(ball.x, 6)
        self.assertAlmostEqual(scene.time, 0.2)

    def test_a_thing_can_remove_itself_while_the_scene_moves(self):
        def leave(ball, scene):
            scene.remove(ball)

        scene = make_scene()
        for x in range(3):
            ball = Ball(x=x)
            ball.every_frame(leave)
            scene.add(ball)
        scene.move(0.1)
        self.assertEqual(scene.things, [])


class SpaceTest(unittest.TestCase):
    def test_box_from_left_to_right_fills_the_screen(self):
        scene = make_scene()
        scene.add(Box(y=50, width=scene.right - scene.left, height=100))
        self.assertNotIn(" ", scene.to_text())

    def test_backdrop_fills_the_screen_and_blends_two_colours(self):
        scene = make_scene()
        scene.add(Backdrop(top=RED, bottom=BLUE))
        lines = scene.to_text(coloured=True).split("\n")
        self.assertNotIn(" ", scene.to_text())
        self.assertIn("38;5;196m", lines[0])
        self.assertIn("38;5;21m", lines[-1])

    def test_backdrop_does_not_flicker(self):
        scene = make_scene()
        scene.add(Backdrop(top="navy", bottom="purple"))
        self.assertEqual(scene.to_text(coloured=True), scene.to_text(coloured=True))
