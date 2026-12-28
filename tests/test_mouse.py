import os
import unittest
from unittest import mock

from ascicle import Particles, Scene
from ascicle.mouse import find_mouse_spots


def make_scene():
    with mock.patch.dict(os.environ, {"COLUMNS": "80", "LINES": "24"}):
        return Scene()


class MouseSpotTest(unittest.TestCase):
    def test_screen_corners_become_scene_edges(self):
        scene = make_scene()
        first, last = find_mouse_spots("\033[<35;1;1M\033[<35;80;24M", scene.view)
        self.assertAlmostEqual(first[0], scene.left, delta=2)
        self.assertAlmostEqual(first[1], 0, delta=3)
        self.assertAlmostEqual(last[0], scene.right, delta=2)
        self.assertAlmostEqual(last[1], 100, delta=3)

    def test_ordinary_typing_is_ignored(self):
        self.assertEqual(find_mouse_spots("hello 12;5M", make_scene().view), [])

    def test_mouse_stays_where_it_was_last_seen(self):
        scene = make_scene()
        scene.mouse.follow([(5, 40), (10, 60)])
        scene.mouse.follow([])
        self.assertEqual((scene.mouse.x, scene.mouse.y), (10, 60))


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
