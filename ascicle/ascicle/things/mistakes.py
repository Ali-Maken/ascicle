import inspect
import unicodedata
from functools import lru_cache


def check_thing(thing, thing_type, tool="add()"):
    if isinstance(thing, thing_type):
        return
    if thing is None:
        raise TypeError(f"{tool} was given None. Does the function that makes your thing end with return?")
    if inspect.isclass(thing):
        raise TypeError(f"{tool} needs a thing. Write {thing.__name__}() with brackets, not {thing.__name__}.")
    raise TypeError(f"{tool} needs a thing, such as Ball() or Box(), not {thing!r}.")


def check_is_not_a_scene(thing):
    is_scene = thing.view is not None
    if is_scene:
        raise TypeError("A scene cannot be put inside something else. Put its things in a Group instead.")


def check_is_new(thing):
    if thing.group:
        raise ValueError("add() was given something that is already in the scene or a group. Make a new one each time.")


def check_is_not_around(thing, groups_around):
    if thing in groups_around:
        raise ValueError("A group cannot be put inside itself.")


def check_is_inside(thing, things):
    if thing not in things:
        raise ValueError("remove() was given something that is not in the scene or group. Was it already removed?")


def check_function(function):
    if not callable(function):
        raise TypeError("Give the function by its name, without brackets: every_frame(move), not every_frame(move()).")


def check_range(name, value):
    is_list = isinstance(value, list)
    if is_list:
        raise TypeError(f"{name} needs round brackets for a range: {tuple(value)}, not {value}.")

    is_range = isinstance(value, tuple)
    if is_range and len(value) != 2:
        raise ValueError(f"{name} needs one number or a range of two numbers, such as (3, 5), not {value}.")

    is_backwards = is_range and value[0] > value[1]
    if is_backwards:
        raise ValueError(f"{name}={value} is backwards. Write the smaller number first: {value[::-1]}.")


def check_single_numbers(**settings):
    for name, value in settings.items():
        is_range = isinstance(value, (tuple, list))
        if is_range:
            raise TypeError(f"{name} takes one number, not a range such as {value}.")


def check_not_zero(name, value):
    if value == 0:
        raise ValueError(f"{name} cannot be 0.")


def check_small_box(columns, rows, seconds, below):
    for name, value in {"columns": columns, "rows": rows}.items():
        is_usable = isinstance(value, int) and value >= 1
        if not is_usable:
            raise ValueError(f"play_small needs {name} as a whole number of 1 or more, not {value!r}.")

    is_usable_time = isinstance(seconds, (int, float)) and seconds > 0
    if seconds is not None and not is_usable_time:
        raise ValueError(f"play_small needs seconds as a number above 0, not {seconds!r}.")

    if not isinstance(below, str):
        raise TypeError('below must be words in quotes, such as "Good evening.". Use \\n to start a new line.')


def check_light(light):
    if light is None:
        raise TypeError("The function you gave to Drawn returned nothing for a point. Does it always end with return?")


@lru_cache(maxsize=10_000)
def check_letter_width(text):
    for letter in text:
        is_invisible = unicodedata.category(letter) == "Cc" and letter != "\n"
        if is_invisible:
            raise ValueError(f"Tabs and other invisible letters do not fit. Use spaces instead: {text!r}.")

        is_wide = unicodedata.east_asian_width(letter) in "WF"
        is_joined_to_the_last = unicodedata.category(letter) in ("Mn", "Me", "Cf")
        if is_wide or is_joined_to_the_last:
            raise ValueError(f"Every letter must be one letter wide, so emoji do not fit: {text!r}.")


def check_letters(letters):
    is_usable = isinstance(letters, str) and letters and "\n" not in letters
    if not is_usable:
        raise ValueError(f'letters needs text from dark to bright, such as letters=".:x%#", not {letters!r}.')
    check_letter_width(letters)


def check_sprite(versions):
    if isinstance(versions, str):
        raise TypeError("versions needs a list, also for one drawing: bird.versions = [drawing].")

    is_list = any(isinstance(version, (list, tuple)) for version in versions)
    if is_list:
        raise TypeError("Put a star before a list of drawings: Sprite(*drawings), not Sprite(drawings).")

    is_text = all(isinstance(version, str) for version in versions)
    if not is_text:
        raise TypeError('A Sprite needs a drawing made of letters, such as Sprite("><>", height=5).')

    has_letters = versions and all(version.strip() for version in versions)
    if not has_letters:
        raise ValueError('A Sprite needs a drawing made of letters, such as Sprite("><>", height=5).')
    for version in versions:
        check_letter_width(version)


def check_polygon(points, settings):
    if len(points) < 3:
        raise ValueError(f"A Polygon needs at least 3 points, not {len(points)}.")
    if "width" in settings or "height" in settings:
        raise TypeError("A Polygon has no width or height. Its points decide its size.")


def refuse_to_turn_the_sky():
    raise ValueError("A Backdrop always runs from the top of the window to the bottom, so it cannot rotate.")


def refuse_to_resize_words():
    raise ValueError("Text is always one letter high in a terminal. Use a Sprite for letters that have a size.")
