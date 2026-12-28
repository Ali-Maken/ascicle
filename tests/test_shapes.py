import unittest

from ascicle import Backdrop, Ball, Box, Drawn, Group, Particles, Ring, Scene
from tests.helpers import make_scene, print_things


def print_ball(columns, rows):
    ball = Ball(y=50, width=60, height=60)
    return print_things(ball, columns=columns, rows=rows).split("\n")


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


class RingTest(unittest.TestCase):
    def test_ring_has_a_hole(self):
        ring = Ring(width=40, height=40, thickness=5)
        self.assertEqual(ring.light_at(0, 0), 0)
        self.assertEqual(ring.light_at(14, 0), 0)
        self.assertGreater(ring.light_at(17, 0), 0)
        self.assertEqual(ring.light_at(21, 0), 0)


class DrawnTest(unittest.TestCase):
    def test_drawn_uses_the_function_it_is_given(self):
        def left_half(x, y):
            return 0.5 if x < 0 else 0

        scene = Scene()
        scene.add(Drawn(left_half, y=50, width=40, height=40))
        middle_line = scene.to_text().split("\n")[scene.view.rows // 2]
        middle = scene.view.columns // 2
        self.assertEqual(middle_line[middle - 3 : middle + 3], "+++   ")

    def test_giving_a_new_function_changes_the_picture(self):
        drawn = Drawn(lambda x, y: 0.9, y=50)
        scene = Scene()
        scene.add(drawn)
        text_before = scene.to_text()
        drawn.light_at = lambda x, y: 0.2
        self.assertNotEqual(scene.to_text(), text_before)


class FlippedDrawnTest(unittest.TestCase):
    def test_flipped_drawn_shape_faces_the_other_way(self):
        def left_half(x, y):
            return 0.9 if x < 0 else 0

        group = Group(y=50, flipped=True)
        group.add(Drawn(left_half, width=40, height=40))
        middle_line = print_things(group).split("\n")[12]
        self.assertEqual(middle_line[:39].strip(), "")
        self.assertNotEqual(middle_line[40:].strip(), "")


class MovingSurfaceTest(unittest.TestCase):
    def test_drawn_water_keeps_moving_with_time(self):
        scene = make_scene()
        scene.add(Drawn(lambda x, y: 0.2 + scene.time, y=50))
        text_before = scene.to_text()
        scene.move(0.5)
        self.assertNotEqual(scene.to_text(), text_before)

    def test_still_drawn_shape_is_measured_once(self):
        points = []

        def remember_point(x, y):
            points.append((x, y))
            return 0.5

        scene = make_scene()
        scene.add(Drawn(remember_point, y=50, still=True))
        scene.to_text()
        measured_once = len(points)
        scene.to_text()
        self.assertEqual(len(points), measured_once)


class ShapeVisibilityTest(unittest.TestCase):
    def test_tiny_shapes_never_blink_as_they_move(self):
        for shape in (Ball(width=1, height=1), Box(width=1, height=1)):
            for step in range(40):
                shape.x, shape.y = step * 0.37, 40 + step * 0.37
                self.assertNotEqual(print_things(shape).strip(), "", f"{shape} step {step}")

    def test_shape_with_no_brightness_is_dark_and_still_covers(self):
        wall = Box(y=50, width=80, height=80)
        dark_window = Box(y=50, width=40, height=40, brightness=0)
        middle_line = print_things(wall, dark_window).split("\n")[12]
        self.assertEqual(middle_line[36:44], " " * 8)

    def test_negative_light_shows_nothing(self):
        self.assertEqual(print_things(Drawn(lambda x, y: -0.5, y=50)).strip(), "")


class ZeroSizeTest(unittest.TestCase):
    def test_things_without_a_size_are_simply_not_there(self):
        nothing = Group(y=50, scale=0)
        nothing.add(Ball())
        for thing in (nothing, Ball(y=50, width=0), Box(y=50, height=0), Ring(y=50, width=-3)):
            self.assertEqual(print_things(thing).strip(), "")

    def test_particles_may_shrink_to_nothing(self):
        scene = make_scene()
        scene.add(Particles(y=50, size=2, growth=-4, lifetime=3))
        scene.add(Particles(y=50, size=0))
        scene.move(1 / 15)
        scene.to_text()

    def test_very_thick_ring_is_a_full_disc(self):
        middle_line = print_things(Ring(y=50, width=40, height=40, thickness=90)).split("\n")[12]
        self.assertNotIn(" ", middle_line[33:47])

    def test_backdrop_works_in_a_one_row_terminal(self):
        scene = make_scene(rows=1)
        scene.add(Backdrop())
        self.assertEqual(len(scene.to_text()), 80)


class ColourTest(unittest.TestCase):
    def test_named_colour_is_used(self):
        scene = Scene()
        scene.add(Ball(y=50, width=60, height=60, colour="cream"))
        self.assertIn("\033[38;5;230m", scene.to_text(coloured=True))

    def test_list_of_terminal_colours_is_used(self):
        scene = Scene()
        scene.add(Ball(y=50, width=60, height=60, colour=[17, 45]))
        text = scene.to_text(coloured=True)
        self.assertIn("\033[38;5;17m", text)
        self.assertIn("\033[38;5;45m", text)

    def test_plain_text_has_no_colour_codes(self):
        scene = Scene()
        scene.add(Ball(y=50, width=60, height=60, colour="red"))
        self.assertNotIn("\033", scene.to_text())
