from ascicle.things.mistakes import check_thing
from ascicle.tools.edges import find_outer_edges, find_standing_height
from ascicle.tools.mistakes import (
    check_are_together,
    check_can_turn,
    check_choice,
    check_goal,
    check_numbers,
    check_scale,
    check_shift,
)
from ascicle.tools.movements import find_start, glide, orbit, slide
from ascicle.tools.place import find_outer_place, find_own_step, find_place, find_spot_of


class Tools:
    @property
    def edges(self):
        return find_outer_edges(self)

    def move_to(self, other=None, x=None, y=None, seconds=0):
        check_goal(other, x, y)
        if other is not None:
            check_other(self, other, "move_to()")
            x, y = find_spot_of(other, self)
        glide(self, seconds, x=x, y=y)

    def shift(self, right=None, down=None, seconds=0, forever=False):
        check_shift(right, down)
        own_right, own_down = find_own_step(self, right or 0, down or 0)
        x = find_start(self, "x", seconds) + own_right if own_right else None
        y = find_start(self, "y", seconds) + own_down if own_down else None
        glide(self, seconds, forever, x=x, y=y)

    def next_to(self, other, side="right", gap=0, seconds=0):
        check_other(self, other, "next_to()")
        check_choice("side", side, ["right", "left", "above", "below"])
        check_numbers(gap=gap)
        own, others = self.edges, other.edges
        if side == "right":
            self.step_on_screen(seconds, right=others.right + gap - own.left)
        if side == "left":
            self.step_on_screen(seconds, right=others.left - gap - own.right)
        if side == "above":
            self.step_on_screen(seconds, down=others.top - gap - own.bottom)
        if side == "below":
            self.step_on_screen(seconds, down=others.bottom + gap - own.top)

    def stand_on(self, ground, at="top", seconds=0):
        check_other(self, ground, "stand_on()")
        check_choice("at", at, ["top", "middle"])
        height = find_standing_height(self, ground, at)
        self.step_on_screen(seconds, down=height - self.edges.bottom)

    def rotate(self, degrees, seconds=0, forever=False):
        check_numbers(degrees=degrees)
        check_can_turn([part for part, _ in self.find_parts(find_place(self))])
        direction = -1 if find_outer_place(self).flipped else 1
        glide(self, seconds, forever, angle=find_start(self, "angle", seconds) + direction * degrees)

    def scale_to(self, scale, seconds=0):
        check_scale(scale)
        glide(self, seconds, scale=scale)

    def slide(self, speed, loop=300):
        slide(self, speed, loop)

    def orbit(self, around, width, height, seconds, start=0):
        check_thing(around, Tools, "orbit()")
        orbit(self, around, width, height, seconds, start)

    def step_on_screen(self, seconds, right=None, down=None):
        own_right, own_down = find_own_step(self, right or 0, down or 0)
        is_in_turned_group = find_outer_place(self).angle != 0
        moves_sideways = right is not None or is_in_turned_group
        moves_down = down is not None or is_in_turned_group
        x = self.x + own_right if moves_sideways else None
        y = self.y + own_down if moves_down else None
        glide(self, seconds, x=x, y=y)


def check_other(thing, other, tool):
    check_thing(other, Tools, tool)
    check_are_together(thing, other)
