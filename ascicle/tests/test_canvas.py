import unittest
from dataclasses import replace

from ascicle import Backdrop, Ball, Box, Canvas, Group, Particles, Text
from tests import helpers


def make_scene():
    return helpers.make_scene(columns=81, rows=25)


def print_things(*things):
    return helpers.print_things(*things, columns=81, rows=25).split("\n")


class TextTest(unittest.TestCase):
    def test_one_exact_character_lands_in_the_middle(self):
        lines = print_things(Text("Q", y=50))
        self.assertEqual(lines[12][40], "Q")
        self.assertEqual("".join(lines).strip(), "Q")

    def test_text_is_centred_and_in_the_exact_colour(self):
        scene = make_scene()
        scene.add(Text("OPEN 24h", y=50, colour=[226]))
        self.assertEqual(scene.to_text().split("\n")[12].strip(), "OPEN 24h")
        self.assertEqual(scene.to_text().split("\n")[12].index("O"), 36)
        self.assertIn("\033[38;5;226mOPEN", scene.to_text(coloured=True))

    def test_text_stays_exact_in_front_of_a_wall(self):
        scene = make_scene()
        scene.add(Box(y=50, width=60, height=60, colour=[196], flat=True, brightness=0.3))
        scene.add(Text("OPEN", y=50, colour=[226]))
        self.assertIn("\033[38;5;226mOPEN", scene.to_text(coloured=True))

    def test_several_lines_keep_their_shape(self):
        lines = print_things(Text("/\\\n\\/", y=50))
        self.assertEqual(lines[12][39:41], "/\\")
        self.assertEqual(lines[13][39:41], "\\/")

    def test_spaces_let_the_background_through(self):
        lines = print_things(Box(y=50, width=60, height=60), Text("A B", y=50))
        self.assertNotIn(lines[12][40], " AB")

    def test_steam_never_covers_text(self):
        scene = make_scene()
        scene.add(Text("HELLO", y=50))
        scene.add(Particles(y=50, per_second=90, size=40, layer=5))
        scene.move(1 / 15)
        self.assertIn("HELLO", scene.to_text())

    def test_things_in_front_cover_text(self):
        lines = print_things(Text("HELLO", y=50), Box(y=50, width=60, height=60, layer=1))
        self.assertNotIn("HELLO", "".join(lines))

    def test_text_stays_readable_in_a_flipped_group(self):
        group = Group(y=50, flipped=True)
        group.add(Text("BUS", x=30))
        line = print_things(group)[12]
        self.assertIn("BUS", line)
        self.assertLess(line.index("BUS"), 40)

    def test_a_number_is_written_as_text(self):
        sign = Text(5, y=50)
        self.assertEqual("".join(print_things(sign)).strip(), "5")
        sign.text = 42
        self.assertEqual("".join(print_things(sign)).strip(), "42")

    def test_scale_zero_hides_everything(self):
        group = Group(y=50, scale=0)
        group.add(Text("HELLO"), Ball(), Particles(pushed_by_mouse=True))
        scene = make_scene()
        scene.add(group)
        scene.mouse.follow([(0, 50), (5, 50)])
        scene.move(1 / 15)
        self.assertEqual(scene.to_text().strip(), "")

    def test_text_beyond_the_edge_is_cut_off(self):
        scene = make_scene()
        scene.add(Text("HELLO", x=scene.left - 30, y=50))
        scene.add(Text("HELLO", y=scene.top - 20))
        self.assertEqual(scene.to_text().strip(), "")


class CanvasTest(unittest.TestCase):
    def test_canvas_is_redrawn_by_hand_every_frame(self):
        def draw_clock(canvas, scene):
            canvas.clear()
            canvas.write(f"time {scene.time:.1f}")

        clock = Canvas(y=50)
        clock.every_frame(draw_clock)
        scene = make_scene()
        scene.add(clock)
        scene.move(0.5)
        self.assertIn("time 0.5", scene.to_text())
        scene.move(0.5)
        self.assertIn("time 1.0", scene.to_text())
        self.assertNotIn("time 0.5", scene.to_text())

    def test_canvas_mixes_text_and_shapes(self):
        canvas = Canvas(y=50)
        canvas.add(Ball(width=60, height=60))
        canvas.write("SUN")
        lines = print_things(Backdrop(), canvas)
        self.assertIn("SUN", lines[12])

    def test_every_particle_can_be_moved_by_hand(self):
        def line_up(particles, scene):
            particles.alive = [replace(particle, x=7) for particle in particles.alive]

        particles = Particles(y=50, width=50)
        particles.every_frame(line_up)
        scene = make_scene()
        scene.add(particles)
        scene.move(1 / 15)
        scene.move(1 / 15)
        older_particles = [particle for particle in particles.alive if particle.age > 0.1]
        self.assertTrue(all(particle.x == 7 for particle in older_particles))
