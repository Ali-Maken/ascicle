import unittest

from ascicle import Ball, Box, Polygon
from tests.helpers import make_scene, print_things


def draw(thing):
    text = print_things(thing, columns=80, rows=40)
    return [line.strip() for line in text.split("\n") if line.strip()]


class OutlineTest(unittest.TestCase):
    def test_a_box_gets_a_roof_and_walls(self):
        rows = draw(Box(y=50, width=12.4, height=12.4, flat=True, outline="haze", letters="#"))
        self.assertEqual(set(rows[0]), {"_"})
        self.assertRegex(rows[1], r"^\|#+\|$")
        self.assertRegex(rows[-1], r"^\|_+\|$")

    def test_a_mountain_gets_slopes(self):
        rows = draw(Polygon([(-20, 20), (0, -20), (20, 20)], y=50, flat=True, outline="haze", letters="#"))
        middle_row = rows[len(rows) // 2]
        self.assertRegex(middle_row, r"^[/_]+#+[_\\]+$")

    def test_it_has_exactly_its_own_colour(self):
        scene = make_scene()
        scene.add(Box(y=50, width=30, height=30, flat=True, brightness=0.1, outline=[226]))
        self.assertIn("\033[38;5;226m_", scene.to_text(coloured=True))

    def test_the_window_edge_is_not_an_outline(self):
        text = print_things(Box(y=50, width=400, height=400, flat=True, outline="haze"))
        self.assertNotIn("|", text)
        self.assertNotIn("_", text)

    def test_a_box_cut_off_by_the_window_keeps_straight_edges(self):
        scene = make_scene()
        scene.add(Box(x=scene.left - 13, y=50, width=30, height=30, flat=True, outline="haze"))
        text = scene.to_text()
        self.assertNotIn("/", text)
        self.assertNotIn("\\", text)

    def test_nothing_is_outlined_unless_asked(self):
        self.assertNotIn("_", print_things(Box(y=50, width=30, height=30)))

    def test_place_and_size_still_come_first(self):
        box = Box(10, 50, 30, 20)
        self.assertEqual((box.x, box.y, box.width, box.height), (10, 50, 30, 20))

    def test_round_shapes_have_no_outline(self):
        with self.assertRaises(TypeError):
            Ball(outline="haze")

    def test_a_wrong_colour_is_explained(self):
        with self.assertRaisesRegex(ValueError, "Did you mean"):
            Box(outline="hase")
