from ascicle.picture.colours import NAMED_COLOURS, find_steady_tone


def print_colour_chart():
    print(f"{'name':>15}  in a list   from dark to bright")
    for name, colours in NAMED_COLOURS.items():
        print(f"\033[0m{name:>15}", paint_block(find_steady_tone(name)), " ", *map(paint_block, colours))
    print("\033[0m")


def paint_block(colour):
    return f"\033[38;5;{colour}m{colour:>5} ████"


print_colour_chart()
