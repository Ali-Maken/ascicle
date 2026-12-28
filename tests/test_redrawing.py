import unittest

from ascicle import Ball, Scene


class CountingBall(Ball):
    times_measured = 0

    def light_at(self, x, y):
        CountingBall.times_measured += 1
        return super().light_at(x, y)


class RedrawingTest(unittest.TestCase):
    def setUp(self):
        CountingBall.times_measured = 0
        self.ball = CountingBall(y=50, width=40, height=40)
        self.scene = Scene()
        self.scene.add(self.ball)
        self.first_text = self.scene.to_text(coloured=True)

    def test_unchanged_thing_is_not_drawn_again(self):
        times_measured = CountingBall.times_measured
        self.assertEqual(self.scene.to_text(coloured=True), self.first_text)
        self.assertEqual(CountingBall.times_measured, times_measured)

    def test_every_kind_of_change_is_shown(self):
        for setting, value in [("x", 20), ("y", 30), ("width", 60), ("colour", "red"), ("brightness", 0.5)]:
            with self.subTest(setting=setting):
                text_before = self.scene.to_text(coloured=True)
                setattr(self.ball, setting, value)
                self.assertNotEqual(self.scene.to_text(coloured=True), text_before)
