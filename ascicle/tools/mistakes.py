import inspect

from ascicle.tools.place import find_whole


def check_thing(thing, thing_type, tool="add()"):
    if isinstance(thing, thing_type):
        return
    if thing is None:
        raise TypeError(f"{tool} was given None. Does the function that makes your thing end with return?")
    if inspect.isclass(thing):
        raise TypeError(f"{tool} needs a thing. Write {thing.__name__}() with brackets, not {thing.__name__}.")
    raise TypeError(f"{tool} needs a thing, such as Ball() or Box(), not {thing!r}.")


def check_not_zero(name, value):
    if value == 0:
        raise ValueError(f"{name} cannot be 0.")


def check_numbers(**settings):
    for name, value in settings.items():
        is_number = isinstance(value, (int, float)) and not isinstance(value, bool)
        if not is_number:
            raise TypeError(f"{name} needs a number, not {value!r}.")


def check_time(seconds, forever):
    check_numbers(seconds=seconds)
    if seconds < 0:
        raise ValueError(f"seconds cannot be below 0, so not {seconds}.")
    if forever and seconds == 0:
        raise ValueError("forever needs seconds too, so it knows how fast to go.")


def check_goal(other, x, y):
    has_spot = x is not None or y is not None
    is_number = isinstance(other, (int, float))
    if is_number:
        raise TypeError(f"Say which number is which: move_to(x={other}, y=...).")
    if other is None and not has_spot:
        raise ValueError("move_to() needs a thing to go to, or an x or y.")
    if other is not None and has_spot:
        raise ValueError("move_to() goes to a thing, or to an x and y. Not both.")


def check_choice(name, value, choices):
    if value not in choices:
        raise ValueError(f"{name} is one of these: {', '.join(choices)}. Not {value!r}.")


def check_shift(right, down):
    if right is None and down is None:
        raise ValueError("shift() needs to know where to: shift(right=10) or shift(down=10).")
    check_numbers(right=right or 0, down=down or 0)


def check_are_together(thing, other):
    are_both_new = thing.group is None and other.group is None
    are_in_one_whole = find_whole(thing) is find_whole(other)
    if not are_both_new and not are_in_one_whole:
        raise ValueError("These two are not in the same scene or group yet. Add both first, then place them.")


def check_scale(scale):
    check_numbers(scale=scale)
    if scale < 0:
        raise ValueError(f"scale cannot be below 0, so not {scale}. Write 2 for twice as big, or 0.5 for half.")


def check_can_turn(parts):
    if any(part.stays_upright for part in parts):
        raise ValueError("Typed letters always stay upright in a terminal, so a Sprite or Text cannot rotate.")


def check_has_size(outlines):
    if not outlines:
        raise ValueError("This has no size yet. Add something to the group, or add it to a scene first.")


def check_has_ground(surfaces):
    if not surfaces:
        raise ValueError("There is nothing to stand on here. Move it above or below the ground first.")
