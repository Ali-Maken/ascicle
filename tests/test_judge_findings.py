import os
import unittest
from unittest import mock

from ascicle import Backdrop, Ball, Box, Drawn, Group, Particles, Ring, Scene


def make_scene(columns=80, rows=24):
    with mock.patch.dict(os.environ, {"COLUMNS": str(columns), "LINES": str(rows)}):
        return Scene()


def print_things(*things):
    scene = make_scene()
    for thing in things:
        scene.add(thing)
    return scene.to_text()


class VisibilityTest(unittest.TestCase):
    def test_default_particles_show_over_a_backdrop(self):
        scene = make_scene()
        scene.add(Backdrop())
        scene.add(Particles(y=50, width=100, height=60, colour=[196]))
        scene.move(1 / 15)
        self.assertIn("38;5;196m", scene.to_text(coloured=True))

    def test_tiny_particle_never_blinks_as_it_moves(self):
        particles = Particles(per_second=0.02, lifetime=100, size=1)
        for step in range(40):
            scene = make_scene()
            particles.is_flowing = False
            particles.alive = []
            particles.x, particles.y = step * 0.37, 40 + step * 0.37
            scene.add(particles)
            scene.move(1 / 15)
            self.assertLessEqual(len(particles.alive), 2)
            self.assertNotEqual(scene.to_text().strip(), "", f"step {step}")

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


class SpaceTest(unittest.TestCase):
    def test_top_and_bottom_are_the_real_edges_in_a_tall_window(self):
        scene = make_scene(columns=80, rows=60)
        scene.add(Box(y=(scene.top + scene.bottom) / 2, width=300, height=scene.bottom - scene.top))
        self.assertEqual(scene.bottom - scene.top, 150)
        self.assertNotIn(" ", scene.to_text())


class SpeedTest(unittest.TestCase):
    def test_particles_travel_at_the_speed_they_are_given(self):
        particles = Particles(per_second=30, lifetime=4, speed_x=30, speed_y=10)
        scene = make_scene()
        scene.add(particles)
        scene.move(1 / 15)
        for particle in particles.alive:
            self.assertAlmostEqual(particle.x, 30 * particle.age, places=5)
            self.assertAlmostEqual(particle.y, 10 * particle.age, places=5)
