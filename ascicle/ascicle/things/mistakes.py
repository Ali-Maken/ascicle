import inspect


def check_thing(thing, thing_type):
    if isinstance(thing, thing_type):
        return
    if thing is None:
        raise TypeError("add() was given None. Does the function that makes your thing end with return?")
    if inspect.isclass(thing):
        raise TypeError(f"add() needs a thing. Write {thing.__name__}() with brackets, not {thing.__name__}.")
    raise TypeError(f"add() needs a thing, such as Ball() or Box(), not {thing!r}.")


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

    is_backwards = isinstance(value, tuple) and value[0] > value[-1]
    if is_backwards:
        raise ValueError(f"{name}={value} is backwards. Write the smaller number first: {value[::-1]}.")


def check_letters(letters):
    is_usable = isinstance(letters, str) and letters
    if not is_usable:
        raise ValueError(f'letters needs text from dark to bright, such as letters=".:x%#", not {letters!r}.')


def check_sprite(versions):
    is_list = any(isinstance(version, (list, tuple)) for version in versions)
    if is_list:
        raise TypeError("Put a star before a list of drawings: Sprite(*drawings), not Sprite(drawings).")

    is_text = all(isinstance(version, str) for version in versions)
    if not is_text:
        raise TypeError('A Sprite needs a drawing made of letters, such as Sprite("><>", height=5).')

    has_letters = versions and all(version.strip() for version in versions)
    if not has_letters:
        raise ValueError('A Sprite needs a drawing made of letters, such as Sprite("><>", height=5).')


def check_polygon(points, settings):
    if len(points) < 3:
        raise ValueError(f"A Polygon needs at least 3 points, not {len(points)}.")
    if "width" in settings or "height" in settings:
        raise TypeError("A Polygon has no width or height. Its points decide its size.")
