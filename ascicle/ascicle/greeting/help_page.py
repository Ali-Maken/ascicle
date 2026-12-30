from ascicle.greeting.colour_chart import paint

COMMANDS = {
    "ascicle": "a black hole, and your first scene",
    "ascicle colours": "every colour and its name",
    "ascicle help": "this page",
    "python my_scene.py": "plays your scene, and Ctrl+C stops it",
    "python my_scene.py --frame 30": "prints one still picture",
    "python examples/NAME/main.py": "plays an example. NAME is one of these:",
}


def print_help_page():
    print("\n  ascicle makes moving ASCII scenes in the terminal.\n")
    for command, meaning in COMMANDS.items():
        pale_blue = 110
        print(" ", paint(f"{command:<32}", pale_blue), meaning)
    print(f"{'':34} city, mountains, train, autumn,")
    print(f"{'':34} aquarium, coffee_cup, solar_system")
    print("\n  Examples and a one-page guide, LEARN.md:  github.com/Ali-Maken/ascicle\n")


if __name__ == "__main__":
    print_help_page()
