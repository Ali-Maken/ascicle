def find_colours(colour):
    if isinstance(colour, str):
        return NAMED_COLOURS[colour]
    return colour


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
}
