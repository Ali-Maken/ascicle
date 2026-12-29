import unittest

from ascicle import Backdrop, Ball, Box, Drawn, Group, Particles, Polygon, Ring, Scene, Stars, Text
from ascicle.picture.colours import blend_colours
from tests.helpers import is_reddish, make_scene, print_things, read_colours_behind, read_letter_colours


def count_yellow_parts(scene):
    colours = read_letter_colours(scene.to_text(coloured=True))
    return sum(red > 1.2 * blue and green > 1.2 * blue for red, green, blue in colours)


def find_average_colour(line):
    colours = read_letter_colours(line)
    return [sum(strengths) / len(colours) for strengths in zip(*colours)]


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


def find_red_of_a_wall(**settings):
    scene = make_scene()
    scene.add(Box(y=50, width=300, height=300, colour=[196], flat=True, **settings))
    text = scene.to_text(coloured=True)
    return max(read_letter_colours(text))[0]


class ColourTest(unittest.TestCase):
    def test_named_colour_is_used(self):
        scene = Scene()
        scene.add(Ball(y=50, width=60, height=60, colour="cream"))
        red, green, blue = max(read_letter_colours(scene.to_text(coloured=True)))
        self.assertGreater(red, 0.95)
        self.assertGreater(green, blue)

    def test_list_of_terminal_colours_is_used(self):
        scene = Scene()
        scene.add(Box(y=50, width=60, height=60, colour=[17, 45], flat=True))
        self.assertIn("\033[38;5;45m", scene.to_text(coloured=True))

    def test_colours_change_smoothly_with_the_light(self):
        scene = make_scene()
        scene.add(Ball(y=50, width=60, height=60, colour=[17, 45]))
        self.assertGreater(len(set(read_letter_colours(scene.to_text(coloured=True)))), 5)

    def test_only_letters_have_colour(self):
        scene = make_scene()
        scene.add(Backdrop(top="orange", bottom="pink"))
        scene.add(Ball(y=50, width=40, height=40, colour="red", glow=20))
        scene.add(Text("OPEN", y=50, colour="yellow"))
        colours_behind = read_colours_behind(scene.to_text(coloured=True))
        self.assertEqual(len(colours_behind), 1)
        self.assertLess(max(colours_behind[0]), 0.05)

    def test_letters_are_dimmer_on_dimmer_things(self):
        dim_letter = find_red_of_a_wall(brightness=0.2)
        bright_letter = find_red_of_a_wall(brightness=0.8)
        self.assertLess(dim_letter, bright_letter)

    def test_plain_text_has_no_colour_codes(self):
        scene = Scene()
        scene.add(Ball(y=50, width=60, height=60, colour="red"))
        self.assertNotIn("\033", scene.to_text())


class GlowTest(unittest.TestCase):
    def test_glow_lights_the_space_around_a_shape_and_fades(self):
        middle_line = print_things(Ball(y=50, width=20, height=20, glow=40)).split("\n")[12]
        dark_to_bright = " .:-=+*#%@"
        beside, further, far = (dark_to_bright.index(middle_line[column]) for column in (46, 52, 75))
        self.assertGreater(beside, further)
        self.assertGreater(further, 0)
        self.assertEqual(far, 0)

    def test_glow_never_darkens_a_bright_wall_behind_it(self):
        wall = Box(y=50, width=80, height=80, colour=[21])
        lamp = Ball(y=50, width=10, height=10, glow=20, colour=[196], brightness=0.5)
        scene = make_scene()
        scene.add(wall)
        text_before = scene.to_text().split("\n")[3]
        scene.add(lamp)
        self.assertEqual(scene.to_text().split("\n")[3], text_before)

    def test_things_in_front_cover_the_glow(self):
        lamp = Ball(y=50, width=10, height=10, glow=30, colour=[196])
        dark_wall = Box(y=50, width=90, height=90, brightness=0.1, colour=[21], layer=1)
        scene = make_scene()
        scene.add(lamp)
        scene.add(dark_wall)
        self.assertFalse(any(is_reddish(colour) for colour in read_letter_colours(scene.to_text(coloured=True))))

    def test_glow_leaves_no_square_around_itself(self):
        scene = make_scene()
        scene.add(Box(y=50, width=200, height=100, colour=[21], flat=True, brightness=0.5))
        corner = scene.to_text(coloured=True)[:50]
        scene.add(Ball(y=50, width=10, height=10, colour=[196], glow=44))
        self.assertEqual(scene.to_text(coloured=True)[:50], corner)

    def test_every_shape_can_glow(self):
        square = [(-10, -10), (10, -10), (10, 10), (-10, 10)]
        drawn = Drawn(lambda x, y: 0.5, y=50, width=20, height=20, glow=20)
        polygon = Polygon(square, y=50, glow=20)
        for shape in (Ball(y=50, glow=20), Box(y=50, glow=20), Ring(y=50, glow=20), polygon, drawn):
            self.assertNotEqual(print_things(shape).split("\n")[12][47], " ")


class OwnNumbersTest(unittest.TestCase):
    def test_a_shape_can_carry_its_own_size(self):
        square = [(-10, -10), (10, -10), (10, 10), (-10, 10)]
        for shape in (Ball(y=50), Box(y=50), Ring(y=50), Polygon(square, y=50)):
            before = print_things(shape)
            shape.size = 1.2
            self.assertEqual(print_things(shape), before)


class GrainTest(unittest.TestCase):
    def test_grain_makes_a_flat_wall_uneven(self):
        smooth = print_things(Box(y=50, width=80, height=80)).split("\n")[12][30:50]
        rough = print_things(Box(y=50, width=80, height=80, grain=0.8)).split("\n")[12][30:50]
        self.assertGreater(len(set(rough)), len(set(smooth)))

    def test_grain_moves_with_the_shape(self):
        scene = make_scene()
        width_of_a_character = scene.view.x_of(1) - scene.view.x_of(0)
        here = print_things(Ball(y=50, width=40, height=40, grain=0.8)).split("\n")[12]
        moved = print_things(Ball(x=width_of_a_character * 5, y=50, width=40, height=40, grain=0.8)).split("\n")[12]
        self.assertEqual(here.strip(), moved.strip())


class PolygonTest(unittest.TestCase):
    def test_flat_polygon_has_the_same_outline_as_a_round_one(self):
        letter_v = [(-30, -30), (0, 10), (30, -30), (0, 30)]
        for scale, flipped in [(1, False), (0.6, True), (0.02, False)]:
            with self.subTest(scale=scale, flipped=flipped):
                outlines = []
                for flat in (True, False):
                    group = Group(x=3, y=50, scale=scale, flipped=flipped)
                    group.add(Polygon(letter_v, flat=flat))
                    scene = make_scene()
                    scene.add(group)
                    scene.to_text()
                    outlines.append({spot for drawing in scene.drawings.values() for spot in drawing.solid})
                self.assertEqual(*outlines)
    def test_outline_with_a_dent_stays_open_in_the_dent(self):
        letter_v = Polygon([(-30, -30), (0, 10), (30, -30), (0, 30)], y=50)
        lines = print_things(letter_v).split("\n")
        self.assertEqual(lines[7][40], " ")
        self.assertNotEqual(lines[15][40], " ")

    def test_flipped_polygon_faces_the_other_way_and_is_lit_from_the_same_side(self):
        pointing_left = [(-30, 0), (20, -20), (20, 20)]
        pointing_right = [(30, 0), (-20, -20), (-20, 20)]
        group = Group(y=50, flipped=True)
        group.add(Polygon(pointing_left))
        self.assertEqual(print_things(group), print_things(Polygon(pointing_right, y=50)))

    def test_new_points_change_the_picture(self):
        scene = make_scene()
        flag = Polygon([(-10, -10), (10, 0), (-10, 10)], y=50)
        scene.add(flag)
        text_before = scene.to_text()
        flag.points = [(-30, -30), (30, 0), (-30, 30)]
        self.assertNotEqual(scene.to_text(), text_before)

    def test_polygon_can_be_scaled_and_rough(self):
        group = Group(y=50, scale=2)
        group.add(Polygon([(-10, 10), (0, -10), (10, 10)], grain=0.5))
        self.assertGreater(len(print_things(group).strip()), 100)


class LightTest(unittest.TestCase):
    def test_planet_is_brightest_on_the_side_facing_its_sun(self):
        sun = Ball(x=60, y=50, glow=5)
        planet = Ball(x=-20, y=50, width=40, height=40, lit_by=sun)
        middle_line = print_things(sun, planet).split("\n")[12]
        dark_to_bright = " .:-=+*#%@"
        left_side, right_side = dark_to_bright.index(middle_line[24]), dark_to_bright.index(middle_line[38])
        self.assertGreater(right_side, left_side)

    def test_still_planet_is_redrawn_when_its_sun_moves(self):
        sun = Ball(x=60, y=50)
        planet = Ball(y=50, width=40, height=40, lit_by=sun)
        scene = make_scene()
        scene.add(planet)
        scene.add(sun)
        planet_before = scene.to_text().split("\n")[12][30:50]
        sun.x = -60
        self.assertNotEqual(scene.to_text().split("\n")[12][30:50], planet_before)

    def test_glowing_shape_is_not_darker_on_one_side(self):
        middle_line = print_things(Ball(y=50, width=60, height=60, glow=10)).split("\n")[12]
        self.assertEqual(middle_line[30], middle_line[49])

    def test_flat_shape_has_the_same_light_everywhere(self):
        middle_line = print_things(Box(y=50, width=60, height=60, flat=True, brightness=0.55)).split("\n")[12]
        self.assertEqual(middle_line.strip(), "+" * len(middle_line.strip()))

    def test_flat_box_filled_in_one_go_looks_like_one_drawn_point_by_point(self):
        for x in (0, 0.3, 7.77, 80):
            for size in (0.5, 9, 33.3):
                filled_in_one_go = Box(x=x, y=47, width=size, height=size, flat=True)
                drawn_point_by_point = Box(x=x, y=47, width=size, height=size, flat=True, grain=0.000001)
                self.assertEqual(print_things(filled_in_one_go), print_things(drawn_point_by_point))

    def test_glow_shows_over_dense_but_dark_characters(self):
        dark_wall = Box(y=50, width=160, height=100, flat=True, brightness=0.7, colour=[17])
        lamp = Ball(y=50, width=10, height=10, glow=30, colour=[226], layer=1)
        scene = make_scene()
        scene.add(dark_wall)
        self.assertEqual(count_yellow_parts(scene), 0)
        scene.add(lamp)
        self.assertGreater(count_yellow_parts(scene), 20)

    def test_glowing_ring_keeps_its_hole(self):
        middle_line = print_things(Ring(y=50, width=80, height=80, thickness=4, glow=8)).split("\n")[12]
        self.assertEqual(middle_line[38:42], "    ")

    def test_flattened_ring_is_not_broken(self):
        ring_lines = print_things(Ring(y=50, width=140, height=50, thickness=3), columns=200, rows=60).split("\n")
        columns_with_ink = {column for line in ring_lines for column, character in enumerate(line) if character != " "}
        self.assertEqual(len(columns_with_ink), max(columns_with_ink) - min(columns_with_ink) + 1)

    def test_every_shape_has_a_scale(self):
        self.assertEqual(print_things(Ball(y=50, scale=2)), print_things(Ball(y=50, width=20, height=20)))


class BlendTest(unittest.TestCase):
    def test_blend_goes_from_one_colour_to_the_other(self):
        red, blue = 196, 21
        self.assertEqual(blend_colours(red, blue, 0), (1, 0, 0))
        self.assertEqual(blend_colours(red, blue, 0.5), (0.5, 0, 0.5))
        self.assertEqual(blend_colours(red, blue, 1), (0, 0, 1))

    def test_sky_goes_through_its_middle_colour(self):
        scene = make_scene()
        scene.add(Backdrop(top=[21], middle=[196], bottom=[46]))
        lines = scene.to_text(coloured=True).split("\n")
        strongest = [find_average_colour(lines[row]) for row in (0, 12, 23)]
        red, green, blue = 0, 1, 2
        self.assertEqual([colour.index(max(colour)) for colour in strongest], [blue, red, green])

    def test_glow_melts_into_the_sky(self):
        scene = make_scene()
        scene.add(Backdrop(top=[21], bottom=[21]))
        scene.add(Ball(y=50, width=10, height=10, colour=[231], glow=40))
        self.assertGreater(len(set(read_letter_colours(scene.to_text(coloured=True)))), 5)


class StarsTest(unittest.TestCase):
    def test_stars_fill_the_sky_and_twinkle_without_moving(self):
        scene = make_scene()
        scene.add(Stars(count=100))
        places_before = [index for index, character in enumerate(scene.to_text()) if character not in " \n"]
        colours_before = scene.to_text(coloured=True)
        for _ in range(10):
            scene.move(1 / 15)
        places_after = [index for index, character in enumerate(scene.to_text()) if character not in " \n"]
        self.assertGreater(len(places_before), 80)
        self.assertEqual(places_before, places_after)
        self.assertNotEqual(scene.to_text(coloured=True), colours_before)


class LettersTest(unittest.TestCase):
    def test_a_shape_uses_its_own_letters(self):
        text = print_things(Ball(y=50, width=80, height=80, letters="abc"))
        self.assertEqual(set(text), set("abc \n"))

    def test_the_last_letter_is_the_brightest(self):
        for brightness, letter in [(0.15, "a"), (0.5, "b"), (1, "c")]:
            with self.subTest(brightness=brightness):
                text = print_things(Box(y=50, width=80, height=80, flat=True, brightness=brightness, letters="abc"))
                middle_line = text.split("\n")[12]
                self.assertEqual(middle_line[40], letter)

    def test_letters_stay_when_light_falls_on_them(self):
        wall = Box(y=50, width=80, height=80, flat=True, brightness=0.3, letters="ab")
        lamp = Ball(y=50, width=4, height=4, glow=20, layer=1)
        steam = Particles(y=50, width=40, height=40, layer=2)
        self.assertLessEqual({"a", "b"}, set(print_things(lamp, wall, steam)))

    def test_other_shapes_keep_the_usual_letters(self):
        plain = print_things(Ball(y=50, width=80, height=80))
        with_usual_letters = print_things(Ball(y=50, width=80, height=80, letters=".:-=+*#%@"))
        self.assertEqual(plain, with_usual_letters)


class PointsTest(unittest.TestCase):
    def test_points_may_be_lists(self):
        with_lists = Polygon([[-20, 10], [0, -15], [20, 10]], y=50)
        with_pairs = Polygon([(-20, 10), (0, -15), (20, 10)], y=50)
        self.assertEqual(print_things(with_lists), print_things(with_pairs))
