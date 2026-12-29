import unittest

from ascicle import Ball, Box, Group, Particles, Text
from tests.helpers import make_scene

MIDDLE = "41;13"


class SignalTest(unittest.TestCase):
    def test_screen_corners_become_scene_edges(self):
        scene = make_scene()
        scene.mouse.read("\033[<35;1;1M", scene.view)
        self.assertAlmostEqual(scene.mouse.x, scene.left, delta=2)
        self.assertAlmostEqual(scene.mouse.y, 0, delta=3)
        scene.mouse.read("\033[<35;80;24M", scene.view)
        self.assertAlmostEqual(scene.mouse.x, scene.right, delta=2)
        self.assertAlmostEqual(scene.mouse.y, 100, delta=3)

    def test_ordinary_typing_is_ignored(self):
        scene = make_scene()
        scene.mouse.read("hello 12;5M", scene.view)
        self.assertFalse(scene.mouse.has_moved)

    def test_mouse_stays_where_it_was_last_seen(self):
        scene = make_scene()
        scene.mouse.read("\033[<35;80;24M", scene.view)
        last_x = scene.mouse.x
        scene.mouse.read("", scene.view)
        self.assertEqual(scene.mouse.x, last_x)

    def test_signal_arriving_in_two_halves_is_not_lost(self):
        scene = make_scene()
        scene.mouse.read("\033[<0;40;12M", scene.view)
        scene.mouse.read("\033[<0;4", scene.view)
        self.assertTrue(scene.mouse.is_down)
        scene.mouse.read("0;12m", scene.view)
        self.assertFalse(scene.mouse.is_down)

    def test_scroll_wheel_is_not_a_press(self):
        scene = make_scene()
        scene.mouse.read("\033[<64;40;12M", scene.view)
        self.assertFalse(scene.mouse.is_down)


class HoverTest(unittest.TestCase):
    def hover_middle(self, *things):
        scene = make_scene()
        for thing in things:
            scene.add(thing)
        scene.to_text()
        scene.mouse.read(f"\033[<35;{MIDDLE}M", scene.view)
        scene.move(1 / 15)
        return scene.mouse

    def test_nothing_is_near_or_under_the_mouse_until_it_moves(self):
        ball = Ball(y=50, width=60, height=60)
        scene = make_scene()
        scene.add(ball)
        scene.to_text()
        scene.move(1 / 15)
        self.assertFalse(scene.mouse.is_over(ball))
        self.assertFalse(scene.mouse.is_near(ball, distance=1000))

    def test_mouse_is_over_a_shape_and_its_groups(self):
        wheel = Ball(x=10, width=20, height=20)
        car = Group(x=-10, y=50)
        car.add(wheel)
        far_away = Ball(x=70, y=50)
        mouse = self.hover_middle(car, far_away)
        self.assertTrue(mouse.is_over(wheel))
        self.assertTrue(mouse.is_over(car))
        self.assertFalse(mouse.is_over(far_away))

    def test_covered_things_are_not_under_the_mouse(self):
        behind = Box(y=50, width=40, height=40)
        in_front = Box(y=50, width=40, height=40)
        mouse = self.hover_middle(behind, in_front)
        self.assertTrue(mouse.is_over(in_front))
        self.assertFalse(mouse.is_over(behind))

    def test_steam_does_not_get_in_the_way(self):
        cup = Box(y=50, width=40, height=40)
        steam = Particles(y=50, size=40, thickness=3, per_second=60)
        self.assertTrue(self.hover_middle(cup, steam).is_over(cup))

    def test_near_is_measured_from_the_middle_even_inside_groups(self):
        wheel = Ball(x=10)
        car = Group(y=50, scale=3, flipped=True)
        car.add(wheel)
        mouse = self.hover_middle(car)
        self.assertTrue(mouse.is_near(wheel, distance=35))
        self.assertFalse(mouse.is_near(wheel, distance=25))


class ClickTest(unittest.TestCase):
    def click_middle(self, *things):
        self.clicked = []
        scene = make_scene()
        for thing in things:
            scene.add(thing)
        scene.to_text()
        scene.mouse.read(f"\033[<0;{MIDDLE}M\033[<0;{MIDDLE}m", scene.view)
        scene.move(1 / 15)
        scene.move(1 / 15)
        return self.clicked

    def remember(self, thing, scene):
        self.clicked.append(thing)

    def test_quick_click_reaches_the_thing_once(self):
        ball = Ball(y=50, width=40, height=40)
        ball.on_click(self.remember)
        self.assertEqual(self.click_middle(ball), [ball])

    def test_clicking_a_part_clicks_its_group(self):
        car = Group(y=50)
        car.add(Ball(width=40, height=40))
        car.on_click(self.remember)
        self.assertEqual(self.click_middle(car), [car])

    def test_only_the_front_thing_is_clicked(self):
        behind = Ball(y=50, width=40, height=40)
        behind.on_click(self.remember)
        in_front = Ball(y=50, width=40, height=40, layer=1)
        in_front.on_click(self.remember)
        self.assertEqual(self.click_middle(in_front, behind), [in_front])

    def test_text_can_be_a_button(self):
        button = Text("START", y=50)
        button.on_click(self.remember)
        self.assertEqual(self.click_middle(button), [button])

    def test_clicking_empty_space_does_nothing(self):
        ball = Ball(x=70, y=50)
        ball.on_click(self.remember)
        self.assertEqual(self.click_middle(ball), [])


class PushTest(unittest.TestCase):
    def sweep_right(self, **settings):
        particles = Particles(y=50, per_second=30, lifetime=2, **settings)
        scene = make_scene()
        scene.add(particles)
        scene.mouse.follow([(-5, 50)])
        scene.move(1 / 15)
        scene.mouse.follow([(5, 50)])
        scene.move(1 / 15)
        return particles.alive

    def test_mouse_pushes_nearby_particles_the_way_it_moves(self):
        alive = self.sweep_right(pushed_by_mouse=True)
        self.assertTrue(all(particle.wind_x > 5 for particle in alive))

    def test_particles_ignore_the_mouse_unless_asked(self):
        alive = self.sweep_right()
        self.assertTrue(all(particle.wind_x == 0 for particle in alive))

    def test_particles_out_of_reach_are_not_pushed(self):
        alive = self.sweep_right(pushed_by_mouse=True, x=60)
        self.assertTrue(all(particle.wind_x == 0 for particle in alive))

    def test_resting_mouse_pushes_nothing(self):
        particles = Particles(y=50, per_second=30, lifetime=2, pushed_by_mouse=True)
        scene = make_scene()
        scene.add(particles)
        scene.mouse.follow([(0, 50)])
        scene.move(1 / 15)
        scene.mouse.follow([])
        scene.move(1 / 15)
        self.assertTrue(all(particle.wind_x == 0 for particle in particles.alive))

    def test_steam_pushed_down_does_not_start_falling(self):
        particles = Particles(y=50, per_second=30, lifetime=2, speed_y=-5, pushed_by_mouse=True)
        scene = make_scene()
        scene.add(particles)
        scene.mouse.follow([(0, 40), (0, 50)])
        scene.move(1 / 15)
        self.assertTrue(all(particle.speed_y + particle.wind_y <= 0 for particle in particles.alive))

    def test_still_particles_can_be_pushed_up(self):
        particles = Particles(y=50, per_second=30, lifetime=2, pushed_by_mouse=True)
        scene = make_scene()
        scene.add(particles)
        scene.mouse.follow([(0, 60), (0, 50)])
        scene.move(1 / 15)
        self.assertTrue(all(particle.wind_y < 0 for particle in particles.alive))


class WayToTest(unittest.TestCase):
    def make_mouse_at(self, x, y):
        scene = make_scene()
        scene.mouse.follow([(x, y)])
        return scene.mouse

    def test_points_from_the_mouse_to_the_thing_with_length_one(self):
        away_x, away_y = self.make_mouse_at(10, 20).way_to(Ball(x=40, y=60))
        self.assertAlmostEqual(away_x, 0.6)
        self.assertAlmostEqual(away_y, 0.8)

    def test_counts_the_way_the_thing_counts_inside_groups(self):
        for flipped, expected in ((False, 1), (True, -1)):
            group = Group(x=30, y=50, scale=2, flipped=flipped)
            ball = Ball()
            group.add(ball)
            with self.subTest(flipped=flipped):
                self.assertEqual(self.make_mouse_at(0, 50).way_to(ball), (expected, 0))

    def test_a_turned_around_group_still_counts_like_the_scene(self):
        fish = Group(x=30, y=50, flipped=True)
        self.assertEqual(self.make_mouse_at(0, 50).way_to(fish), (1, 0))

    def test_gives_no_way_before_the_mouse_moves(self):
        self.assertEqual(make_scene().mouse.way_to(Ball(x=40)), (0, 0))

    def test_never_freezes_a_thing_right_under_the_mouse(self):
        self.assertEqual(self.make_mouse_at(40, 50).way_to(Ball(x=40, y=50)), (1, 0))


class ChangingWhileClickingTest(unittest.TestCase):
    def show(self, *things):
        scene = make_scene()
        scene.add(*things)
        scene.to_text()
        return scene

    def click_in_the_middle(self, scene, times=1):
        scene.mouse.read(f"\033[<0;{MIDDLE}M" * times, scene.view)
        scene.move(1 / 15)

    def test_a_click_that_adds_another_click_ends(self):
        clicks = []

        def click_again_later(ball, scene):
            clicks.append(ball)
            self.assertLess(len(clicks), 10)
            ball.on_click(click_again_later)

        ball = Ball(y=50, width=40, height=40)
        ball.on_click(click_again_later)
        self.click_in_the_middle(self.show(ball))
        self.assertEqual(len(clicks), 1)

    def test_a_movement_that_adds_a_movement_ends(self):
        moves = []

        def move_again_later(ball, scene):
            moves.append(ball)
            self.assertLess(len(moves), 10)
            ball.every_frame(move_again_later)

        ball = Ball(y=50)
        ball.every_frame(move_again_later)
        self.show(ball).move(1 / 15)
        self.assertEqual(len(moves), 1)

    def test_two_quick_clicks_remove_a_thing_once(self):
        ball = Ball(y=50, width=40, height=40)
        ball.on_click(lambda ball, scene: scene.remove(ball))
        scene = self.show(ball)
        self.click_in_the_middle(scene, times=2)
        self.assertEqual(scene.things, [])

    def test_a_thing_taken_out_of_its_group_no_longer_clicks_it(self):
        clicked = []
        group = Group(x=30, y=20)
        ball = Ball(y=50, width=40, height=40)
        group.add(ball)
        group.on_click(lambda group, scene: clicked.append("group"))
        ball.on_click(lambda ball, scene: clicked.append("ball"))
        group.remove(ball)
        scene = self.show(group, ball)
        self.click_in_the_middle(scene)
        self.assertEqual(clicked, ["ball"])
        self.assertTrue(scene.mouse.is_near(ball, distance=5))
