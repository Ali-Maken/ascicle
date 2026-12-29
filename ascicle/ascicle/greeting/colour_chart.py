from ascicle.picture.colours import NAMED_COLOURS, find_steady_tone


def print_colour_chart():
    print(f"{'name':>15}  in a list   from dark to bright")
    for name, tones in NAMED_COLOURS.items():
        print(f"{name:>15}", show_number(find_steady_tone(name)), " ", *map(show_number, tones))


def show_number(tone):
    return paint(f"{tone:>5} ████", tone)


def paint(text, tone):
    return f"\033[38;5;{tone}m{text}\033[0m"


if __name__ == "__main__":
    print_colour_chart()
