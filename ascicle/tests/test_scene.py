import os
import unittest
from unittest import mock

from ascicle import Backdrop, Ball, Box, Group, Scene, Stars, orbit, slide
from tests.helpers import make_scene, print_things, read_letter_colours

RED = [196]
BLUE = [21]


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
        sky = make_scene()
        sky.add(Backdrop(top=dark_to_bright_blue, bottom=dark_to_bright_blue, brightness=0.15))
        brightest_blue = max(blue for _, _, blue in read_letter_colours(sky.to_text(coloured=True)))
        for height in range(50, 60):
            with self.subTest(height=height):
                scene = make_scene()
                scene.add(Backdrop(top=dark_to_bright_blue, bottom=dark_to_bright_blue, brightness=0.15))
                scene.add(Box(y=50, width=60, height=height, colour=RED))
                blues = [blue for _, _, blue in read_letter_colours(scene.to_text(coloured=True))]
                self.assertLessEqual(max(blues), brightest_blue)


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


class OrbitTest(unittest.TestCase):
    def test_orbit_circles_and_comes_back(self):
        sun, earth = Ball(x=5, y=50), Ball()
        orbit(earth, around=sun, width=60, height=20, seconds=4)
        scene = make_scene()
        scene.add(sun)
        scene.add(earth)
        scene.move(4)
        self.assertAlmostEqual(earth.x, 35)
        self.assertAlmostEqual(earth.y, 50)
        scene.move(2)
        self.assertAlmostEqual(earth.x, -25)

    def test_near_side_is_in_front_and_larger(self):
        sun, earth = Ball(y=50), Ball(scale=2)
        orbit(earth, around=sun, width=60, height=20, seconds=4)
        scene = make_scene()
        scene.add(sun)
        scene.add(earth)
        scene.move(1)
        near_scale = earth.scale
        self.assertAlmostEqual(earth.y, 60)
        self.assertGreater(earth.layer, sun.layer)
        scene.move(2)
        self.assertLess(earth.layer, sun.layer)
        self.assertGreater(near_scale, 2)
        self.assertLess(earth.scale, 2)

    def test_moon_follows_a_moving_planet(self):
        sun, earth, moon = Ball(y=50), Ball(), Ball()
        orbit(earth, around=sun, width=60, height=20, seconds=4)
        orbit(moon, around=earth, width=10, height=4, seconds=1, start=0.5)
        scene = make_scene()
        for thing in (sun, earth, moon):
            scene.add(thing)
        scene.move(4)
        self.assertAlmostEqual(moon.x, earth.x - 5)


    def test_negative_seconds_circles_the_other_way(self):
        sun, earth = Ball(y=50), Ball()
        orbit(earth, around=sun, width=60, height=20, seconds=-4)
        scene = make_scene()
        scene.add(sun, earth)
        scene.move(1)
        self.assertAlmostEqual(earth.y, 40)

    def test_pace_slows_and_stops_an_orbit(self):
        sun, earth = Ball(y=50), Ball()
        orbit(earth, around=sun, width=60, height=20, seconds=4)
        scene = make_scene()
        scene.add(sun, earth)
        scene.pace = 0.5
        scene.move(2)
        self.assertAlmostEqual(earth.y, 60)
        scene.pace = 0
        scene.move(1)
        self.assertAlmostEqual(earth.y, 60)


class AddSeveralTest(unittest.TestCase):
    def test_scene_and_group_take_several_things_at_once(self):
        first, second = Ball(x=-30, y=50), Ball(x=30, y=50)
        scene, group = make_scene(), Group()
        scene.add(first, second)
        group.add(first, second)
        self.assertEqual(scene.things, [first, second])
        self.assertEqual(group.things, [first, second])


class SlideTest(unittest.TestCase):
    def test_slides_at_its_speed_and_comes_back_after_the_loop(self):
        house = Ball(x=-140)
        slide(house, speed=-20, loop=300)
        scene = make_scene()
        scene.add(house)
        scene.move(0.25)
        self.assertAlmostEqual(house.x, -145)
        scene.move(0.5)
        self.assertAlmostEqual(house.x, 145)

    def test_pace_slows_and_stops_everything_that_slides(self):
        house = Ball()
        slide(house, speed=20)
        scene = make_scene()
        scene.add(house)
        scene.pace = 0.5
        scene.move(1)
        self.assertAlmostEqual(house.x, 10)
        scene.pace = 0
        scene.move(1)
        self.assertAlmostEqual(house.x, 10)

    def test_speed_can_change_on_the_way(self):
        car = Ball()
        slide(car, speed=20)
        scene = make_scene()
        scene.add(car)
        car.speed = -10
        scene.move(1)
        self.assertAlmostEqual(car.x, -10)


class WrapAroundTest(unittest.TestCase):
    def test_leaving_one_side_comes_back_on_the_other(self):
        scene = make_scene()
        car = Ball(x=scene.right + 11)
        scene.wrap_around(car, margin=10)
        self.assertAlmostEqual(car.x, scene.left - 9)
        car.x = scene.left - 11
        scene.wrap_around(car, margin=10)
        self.assertAlmostEqual(car.x, scene.right + 9)

    def test_a_row_of_buildings_never_drifts_together(self):
        scene = make_scene()
        first, second = Ball(x=0), Ball(x=26)
        for _ in range(5000):
            for building in (first, second):
                building.x -= 1.7
                scene.wrap_around(building, margin=20)
        loop = scene.right - scene.left + 40
        self.assertAlmostEqual((second.x - first.x) % loop, 26)

    def test_things_on_screen_stay_where_they_are(self):
        scene = make_scene()
        car = Ball(x=scene.right + 5)
        scene.wrap_around(car, margin=10)
        self.assertEqual(car.x, scene.right + 5)


class WrapUpAndDownTest(unittest.TestCase):
    def test_bubble_that_leaves_the_top_comes_back_at_the_bottom(self):
        scene = make_scene()
        bubble = Ball(y=scene.top - 11)
        scene.add(bubble)
        scene.wrap_around(bubble, margin=10)
        self.assertAlmostEqual(bubble.y, scene.bottom + 9)
        bubble.y = scene.bottom + 11
        scene.wrap_around(bubble, margin=10)
        self.assertAlmostEqual(bubble.y, scene.top - 9)

    def test_thing_on_the_screen_stays_where_it_is(self):
        scene = make_scene()
        ball = Ball(x=5, y=50)
        scene.wrap_around(ball)
        self.assertEqual((ball.x, ball.y), (5, 50))


class WaveTest(unittest.TestCase):
    def test_wave_goes_smoothly_between_minus_one_and_one(self):
        scene = make_scene()
        heights = []
        for _ in range(4):
            heights.append(round(scene.wave(seconds=4), 5))
            scene.move(1)
        self.assertEqual(heights, [0, 1, 0, -1])

    def test_a_later_start_lags_behind(self):
        scene = make_scene()
        scene.move(1)
        self.assertAlmostEqual(scene.wave(seconds=4, delay=1), 0)
        scene.move(1)
        self.assertAlmostEqual(scene.wave(seconds=4, delay=1), 1)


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
        first_red, _, first_blue = read_letter_colours(lines[0])[0]
        last_red, _, last_blue = read_letter_colours(lines[-1])[0]
        self.assertGreater(first_red, first_blue)
        self.assertGreater(last_blue, last_red)

    def test_backdrop_does_not_flicker(self):
        scene = make_scene()
        scene.add(Backdrop(top="navy", bottom="purple"))
        self.assertEqual(scene.to_text(coloured=True), scene.to_text(coloured=True))

    def test_top_and_bottom_are_the_real_edges_in_a_tall_window(self):
        scene = make_scene(columns=80, rows=60)
        scene.add(Box(y=(scene.top + scene.bottom) / 2, width=300, height=scene.bottom - scene.top))
        self.assertEqual(scene.bottom - scene.top, 150)
        self.assertNotIn(" ", scene.to_text())


class GroupTest(unittest.TestCase):
    def test_moving_a_group_moves_everything_inside(self):
        group = Group(x=20, y=60)
        group.add(Box(x=-10, y=5))
        group.add(Ball(x=10))
        alone = print_things(Box(x=10, y=65), Ball(x=30, y=60))
        self.assertEqual(print_things(group), alone)

    def test_scaling_a_group_scales_positions_and_sizes(self):
        group = Group(y=50, scale=2)
        group.add(Ball(x=10, y=5, width=10, height=8))
        alone = print_things(Ball(x=20, y=60, width=20, height=16))
        self.assertEqual(print_things(group), alone)

    def test_groups_work_inside_groups(self):
        inner = Group(x=5, scale=2)
        inner.add(Ball(x=3))
        outer = Group(x=10, y=50, scale=2)
        outer.add(inner)
        alone = print_things(Ball(x=32, y=50, width=40, height=40))
        self.assertEqual(print_things(outer), alone)

    def test_flipped_group_is_mirrored_but_still_lit_from_the_upper_left(self):
        group = Group(x=10, y=50, flipped=True)
        group.add(Ball(x=20, width=30, height=30))
        alone = print_things(Ball(x=-10, y=50, width=30, height=30))
        self.assertEqual(print_things(group), alone)

    def test_flipping_twice_changes_nothing(self):
        inner = Group(x=5, flipped=True)
        inner.add(Ball(x=20))
        outer = Group(y=50, flipped=True)
        outer.add(inner)
        self.assertEqual(print_things(outer), print_things(Ball(x=15, y=50)))

    def test_things_inside_a_group_keep_moving(self):
        def slide(ball, scene):
            ball.x += 1

        ball = Ball()
        ball.every_frame(slide)
        group = Group(y=50)
        group.add(ball)
        scene = make_scene()
        scene.add(group)
        scene.move(0.1)
        self.assertEqual(ball.x, 1)

    def test_layers_inside_a_group_do_not_escape_it(self):
        group = Group(y=50, layer=0)
        group.add(Box(layer=50, colour=[196]))
        scene = make_scene()
        scene.add(group)
        scene.add(Box(y=50, layer=1, colour=[21]))
        self.assertNotIn("38;5;196m", scene.to_text(coloured=True))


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


class WindowTest(unittest.TestCase):
    def test_a_resized_scene_looks_as_if_it_started_at_that_size(self):
        resized = make_scene(columns=80, rows=24)
        started_large = make_scene(columns=200, rows=60)
        for scene in (resized, started_large):
            scene.add(Backdrop(), Stars(), Ball(x=30, y=50, width=40, height=40, glow=10))
        resized.to_text()
        with mock.patch.dict(os.environ, {"COLUMNS": "200", "LINES": "60"}):
            resized.fit_window()
        self.assertEqual(resized.to_text(coloured=True), started_large.to_text(coloured=True))
        self.assertEqual(resized.right, started_large.right)
