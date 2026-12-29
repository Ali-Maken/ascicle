import unittest

from ascicle import Group, Sprite
from ascicle.picture.view import View
from tests.helpers import make_scene, print_things, read_letter_colours

SMALL = "ab"
LARGE = """
ABCD
EFGH
IJKL
MNOP
"""


def find_drawn_rows(text):
    return [line.strip() for line in text.split("\n") if line.strip()]


class SpriteTest(unittest.TestCase):
    def test_letters_are_shown_as_typed_when_the_size_fits(self):
        text = print_things(Sprite(LARGE, y=50, height=10), columns=80, rows=40)
        self.assertEqual(find_drawn_rows(text), ["ABCD", "EFGH", "IJKL", "MNOP"])

    def test_it_covers_the_same_share_of_every_window(self):
        for columns, rows in [(80, 40), (160, 80), (400, 200)]:
            with self.subTest(rows=rows):
                drawn = find_drawn_rows(print_things(Sprite(LARGE, y=50, height=50), columns=columns, rows=rows))
                self.assertEqual(len(drawn), rows / 2)
                self.assertEqual(len(drawn[0]), rows / 2)

    def test_the_version_that_fits_best_is_used(self):
        sprite = Sprite(SMALL, LARGE, y=50, height=10)
        self.assertEqual(find_drawn_rows(print_things(sprite, columns=80, rows=10)), ["ab"])
        self.assertEqual(find_drawn_rows(print_things(sprite, columns=80, rows=40))[0], "ABCD")

    def test_it_gets_darker_downwards_unless_it_is_flat(self):
        for flat, colour_count in [(False, 4), (True, 1)]:
            with self.subTest(flat=flat):
                scene = make_scene(columns=80, rows=40)
                scene.add(Sprite(LARGE, y=50, height=10, colour="grey", flat=flat))
                colours = read_letter_colours(scene.to_text(coloured=True))
                self.assertEqual(len(set(colours)), colour_count)
                self.assertEqual(colours, sorted(colours, reverse=True))

    def test_blank_rows_and_spaces_keep_parts_in_line(self):
        bike = Group(y=50)
        bike.add(Sprite("AB  \n    ", height=5), Sprite("    \n  CD", height=5))
        text = print_things(bike, columns=80, rows=40)
        rows = [line for line in text.split("\n") if line.strip()]
        self.assertEqual(rows[1].index("C"), rows[0].index("A") + 2)

    def test_a_flipped_group_mirrors_it(self):
        bird = Group(y=50, flipped=True)
        bird.add(Sprite("(o>/", height=2.5))
        self.assertEqual(find_drawn_rows(print_things(bird, columns=80, rows=40)), ["\\<o)"])

    def test_its_drawing_can_change_while_playing(self):
        scene = make_scene(columns=80, rows=40)
        wings = Sprite("ab", y=50, height=2.5)
        scene.add(wings)
        scene.to_text()
        wings.versions = ["cd"]
        self.assertEqual(scene.to_text().strip(), "cd")

    def test_a_drawing_that_almost_fits_is_shown_as_typed(self):
        scene = make_scene(columns=156, rows=40)
        scene.view = View(156, 40, letter_shape=2.17)
        scene.add(Sprite("ABCDEFGHIJKLMNOP", y=50, height=2.5))
        self.assertEqual(scene.to_text().strip(), "ABCDEFGHIJKLMNOP")

    def test_nothing_is_drawn_without_height(self):
        self.assertEqual(print_things(Sprite(LARGE, y=50, height=0)).strip(), "")

    def test_a_list_of_drawings_without_a_star_is_explained(self):
        with self.assertRaisesRegex(TypeError, r"Sprite\(\*drawings\)"):
            Sprite(["><>", LARGE])
        with self.assertRaisesRegex(TypeError, "Sprite needs"):
            Sprite(None)

    def test_a_sprite_without_letters_is_explained(self):
        for versions in ([], [""], ["  \n "]):
            with self.subTest(versions=versions), self.assertRaisesRegex(ValueError, "Sprite needs"):
                Sprite(*versions)
