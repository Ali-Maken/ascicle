import difflib
from functools import lru_cache


def find_colours(colour):
    check_colour(colour)
    if isinstance(colour, str):
        return tuple(NAMED_COLOURS[colour])
    return tuple(colour)


STRENGTHS = 0, 0.37, 0.53, 0.69, 0.84, 1


@lru_cache(maxsize=10_000)
def pick_colour(dark_to_bright, light):
    position = min(1, max(0, light)) * (len(dark_to_bright) - 1)
    darker = int(position)
    way_to_brighter = round(position - darker, 1)
    is_exact_colour = way_to_brighter == 0
    if is_exact_colour:
        return dark_to_bright[darker]
    return blend_colours(dark_to_bright[darker], dark_to_bright[darker + 1], way_to_brighter)


@lru_cache(maxsize=10_000)
def blend_colours(first, second, amount):
    pairs = zip(red_green_blue(first), red_green_blue(second))
    return tuple(start + (end - start) * amount for start, end in pairs)


@lru_cache(maxsize=10_000)
def add_light(first, first_light, second, second_light):
    pairs = zip(red_green_blue(first), red_green_blue(second))
    return tuple(min(1, one * first_light + other * second_light) for one, other in pairs)


@lru_cache(maxsize=10_000)
def red_green_blue(colour):
    is_blended = isinstance(colour, tuple)
    if is_blended:
        return colour

    is_grey = colour >= 232
    if is_grey:
        grey = (colour - 231) / 25
        return grey, grey, grey

    return STRENGTHS[(colour - 16) // 36], STRENGTHS[(colour - 16) // 6 % 6], STRENGTHS[(colour - 16) % 6]


def check_colour(colour):
    is_number = isinstance(colour, int)
    if is_number:
        raise TypeError(f"Put an exact colour in a list: colour=[{colour}], not colour={colour}.")

    is_unknown_name = isinstance(colour, str) and colour not in NAMED_COLOURS
    if is_unknown_name:
        raise ValueError(f'There is no colour called "{colour}". {suggest_colour(colour)}')

    is_usable = isinstance(colour, str) or is_list_of_terminal_numbers(colour)
    if not is_usable:
        example = '"red" or [52, 124, 203]'
        raise ValueError(f"A colour is a name or a list of numbers from 16 to 255, such as {example}, not {colour!r}.")


def is_list_of_terminal_numbers(colour):
    is_filled_list = isinstance(colour, list) and len(colour) > 0
    return is_filled_list and all(isinstance(number, int) and 16 <= number <= 255 for number in colour)


def suggest_colour(colour):
    similar_names = difflib.get_close_matches(colour, NAMED_COLOURS, n=1, cutoff=0.5)
    if similar_names:
        return f'Did you mean "{similar_names[0]}"?'
    return f"Choose from {', '.join(NAMED_COLOURS)}."


NAMED_COLOURS = {
    "black": [16, 232, 233, 234, 235],
    "grey": [240, 244, 248, 252, 255],
    "white": [250, 252, 254, 255, 231],
    "cream": [137, 180, 187, 223, 230],
    "brown": [94, 130, 136],
    "red": [52, 88, 124, 160, 196],
    "orange": [94, 130, 166, 208, 214],
    "yellow": [136, 178, 220, 226, 228],
    "green": [22, 28, 34, 71, 114],
    "teal": [23, 30, 37, 44, 87],
    "blue": [18, 19, 26, 33, 75],
    "navy": [17, 17, 18, 24, 25],
    "purple": [53, 54, 91, 98, 141],
    "pink": [89, 132, 168, 205, 218],
    "dark grey": [233, 235, 237, 239, 241],
    "dark brown": [52, 58, 58, 94, 94],
    "dark red": [52, 52, 88, 88, 124],
    "dark green": [22, 22, 22, 28, 28],
    "dark teal": [23, 23, 23, 30, 66],
    "dark blue": [17, 17, 18, 24, 60],
    "midnight blue": [17],
    "midnight teal": [23],
    "midnight red": [52],
    "midnight purple": [53],
    "midnight grey": [234],
    "haze": [60],
    "moonlight": [17, 60, 103, 146, 189, 230],
    "fire": [52, 88, 130, 172, 214, 220, 228, 231],
    "ocean": [17, 18, 24, 25, 32, 39, 81],
}
