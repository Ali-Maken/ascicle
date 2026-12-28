import os
import unittest
from unittest import mock

from ascicle import Ball, Box, Group, Scene


def make_scene():
    with mock.patch.dict(os.environ, {"COLUMNS": "120", "LINES": "40"}):
        return Scene()


def print_things(*things):
    scene = make_scene()
    for thing in things:
        scene.add(thing)
    return scene.to_text()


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
