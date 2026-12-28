import unittest

from ascicle import Drawn, Ring, Scene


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
