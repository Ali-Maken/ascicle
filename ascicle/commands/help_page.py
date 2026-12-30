from ascicle.commands.colour_chart import paint

COMMANDS = {
    "ascicle": "a black hole, and your first scene",
    "ascicle colours": "every colour and its name",
    "ascicle examples": "pick a scene and watch it",
    "ascicle examples city": "plays one straight away",
    "ascicle help": "this page",
    "python my_scene.py": "plays your scene, and Ctrl+C stops it",
    "python my_scene.py --frame 30": "prints one still picture",
}


def print_help_page():
    print("\n  ascicle makes moving ASCII scenes in the terminal.\n")
    for command, meaning in COMMANDS.items():
        pale_blue = 110
        print(" ", paint(f"{command:<32}", pale_blue), meaning)
    print("\n  Learn it in one page:  github.com/Ali-Maken/ascicle  (LEARN.md)\n")


if __name__ == "__main__":
    print_help_page()
