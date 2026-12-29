import unittest

from ascicle import Backdrop, Box, Group, Particles
from tests.helpers import is_reddish, make_scene, read_letter_colours


def flow(particles, frames=1):
    scene = make_scene()
    scene.add(particles)
    for _ in range(frames):
        scene.move(1 / 15)
    return particles.alive


class BirthTest(unittest.TestCase):
    def test_particles_are_born_inside_their_area(self):
        still = Particles(x=10, y=50, width=20, height=6, per_second=100, lifetime=1)
        for particle in flow(still):
            self.assertTrue(0 <= particle.x <= 20)
            self.assertTrue(47 <= particle.y <= 53)

    def test_ranges_give_each_particle_its_own_value(self):
        particles = Particles(per_second=100, lifetime=(3, 5), size=(2, 4))
        alive = flow(particles)
        self.assertTrue(all(3 <= particle.lifetime <= 5 for particle in alive))
        self.assertTrue(all(2 <= particle.size <= 4 for particle in alive))
        self.assertGreater(len({particle.size for particle in alive}), 10)

    def test_scene_opens_with_particles_already_flowing(self):
        alive = flow(Particles(per_second=60, lifetime=3))
        self.assertAlmostEqual(len(alive), 180, delta=10)

    def test_slow_births_add_up_over_many_frames(self):
        alive = flow(Particles(per_second=3, lifetime=100), frames=30)
        born_in_the_last_two_seconds = [particle for particle in alive if particle.age < 2]
        self.assertAlmostEqual(len(born_in_the_last_two_seconds), 6, delta=1)


class LifeTest(unittest.TestCase):
    def test_particles_disappear_at_the_end_of_their_lifetime(self):
        alive = flow(Particles(per_second=30, lifetime=1), frames=60)
        self.assertTrue(all(particle.age < 1 for particle in alive))
        self.assertLess(len(alive), 35)

    def test_gravity_pulls_down_and_negative_gravity_lifts(self):
        heavy = flow(Particles(y=50, per_second=30, lifetime=2, gravity=20))
        light = flow(Particles(y=50, per_second=30, lifetime=2, gravity=-20))
        self.assertGreater(max(particle.y for particle in heavy), 60)
        self.assertLess(min(particle.y for particle in light), 40)


class GroupedParticlesTest(unittest.TestCase):
    def test_particles_stay_behind_when_their_group_moves(self):
        smoke = Particles(per_second=30, lifetime=2)
        train = Group(x=0, y=50)
        train.add(smoke)
        scene = make_scene()
        scene.add(train)
        scene.move(1 / 15)
        train.x = 40
        scene.move(1 / 15)
        places = {round(particle.x) for particle in smoke.alive}
        self.assertEqual(places, {0, 40})

    def test_flipped_group_sends_particles_the_other_way(self):
        smoke = Particles(x=10, per_second=30, lifetime=2, speed_x=10)
        train = Group(y=50, flipped=True)
        train.add(smoke)
        scene = make_scene()
        scene.add(train)
        scene.move(1 / 15)
        self.assertGreater(len(smoke.alive), 0)
        self.assertTrue(all(particle.x <= -10 for particle in smoke.alive))


class DrawingTest(unittest.TestCase):
    def test_particles_never_darken_what_is_behind_them(self):
        scene = make_scene()
        scene.add(Box(y=50, width=60, height=60, flat=True, colour=[21]))
        text_before = scene.to_text(coloured=True)
        scene.add(Particles(y=50, per_second=5, lifetime=1, size=20, thickness=0.05, colour=[196]))
        scene.move(1 / 15)
        middle_before = text_before.split("\n")[12]
        middle_after = scene.to_text(coloured=True).split("\n")[12]
        wall_blue = max(blue for _, _, blue in read_letter_colours(middle_before))
        blues_after = [blue for _, _, blue in read_letter_colours(middle_after)]
        self.assertGreaterEqual(min(blues_after), wall_blue)

    def test_thick_particles_cover_a_dark_backdrop(self):
        scene = make_scene()
        scene.add(Backdrop())
        scene.add(Particles(y=50, per_second=50, lifetime=1, size=20, thickness=0.5, colour=[196]))
        scene.move(1 / 15)
        self.assertTrue(any(is_reddish(colour) for colour in read_letter_colours(scene.to_text(coloured=True))))


class SpeedTest(unittest.TestCase):
    def test_pace_slows_particles_too(self):
        particles = Particles(per_second=30, lifetime=4, speed_x=30)
        scene = make_scene()
        scene.add(particles)
        scene.move(1 / 15)
        scene.pace = 0
        places_before = [particle.x for particle in particles.alive]
        scene.move(1)
        self.assertEqual([particle.x for particle in particles.alive], places_before)

    def test_particles_travel_at_the_speed_they_are_given(self):
        particles = Particles(per_second=30, lifetime=4, speed_x=30, speed_y=10)
        scene = make_scene()
        scene.add(particles)
        scene.move(1 / 15)
        for particle in particles.alive:
            self.assertAlmostEqual(particle.x, 30 * particle.age, places=5)
            self.assertAlmostEqual(particle.y, 10 * particle.age, places=5)


class ParticleVisibilityTest(unittest.TestCase):
    def test_default_particles_show_over_a_backdrop(self):
        scene = make_scene()
        scene.add(Backdrop())
        scene.add(Particles(y=50, width=100, height=60, colour=[196]))
        scene.move(1 / 15)
        self.assertTrue(any(is_reddish(colour) for colour in read_letter_colours(scene.to_text(coloured=True))))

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


class SmokeWithLettersTest(unittest.TestCase):
    def draw_smoke_before_a_wall(self, **settings):
        scene = make_scene()
        scene.add(Box(y=50, width=300, height=100, colour="red", flat=True, letters="W"))
        scene.add(Particles(y=50, size=40, per_second=30, colour=[231], **settings))
        for _ in range(5):
            scene.move(1 / 15)
        return scene

    def test_thick_smoke_with_letters_hides_what_is_behind_it(self):
        scene = self.draw_smoke_before_a_wall(letters="oO")
        self.assertEqual(scene.to_text().split("\n")[12][40], "O")
        self.assertEqual(scene.to_text().split("\n")[12][2], "W")
        colour_in_the_middle = read_letter_colours(scene.to_text(coloured=True).split("\n")[12])
        self.assertIn((1, 1, 1), colour_in_the_middle)

    def test_smoke_without_letters_only_brightens_what_is_behind_it(self):
        scene = self.draw_smoke_before_a_wall()
        self.assertEqual(scene.to_text().split("\n")[12][40], "W")

    def test_unusable_letters_are_explained(self):
        with self.assertRaisesRegex(ValueError, "from dark to bright"):
            Particles(letters="")
