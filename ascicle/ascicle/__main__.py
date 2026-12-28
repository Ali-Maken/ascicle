from ascicle.picture.colours import NAMED_COLOURS


def print_colour_chart():
    for name, colours in NAMED_COLOURS.items():
        blocks = [f"\033[38;5;{colour}m{colour:>5} ████" for colour in colours]
        print(f"\033[0m{name:>11}", *blocks)
    print("\033[0m")


print_colour_chart()
