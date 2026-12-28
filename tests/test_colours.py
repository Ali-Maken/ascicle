import unittest

from ascicle import Ball, Scene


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
