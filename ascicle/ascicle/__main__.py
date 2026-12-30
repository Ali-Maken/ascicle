import sys

from ascicle import Scene
from ascicle.greeting.black_hole import make_black_hole
from ascicle.greeting.colour_chart import paint, print_colour_chart
from ascicle.greeting.help_page import print_help_page

FIRST_SCENE = """\
from ascicle import Ball, Scene

scene = Scene()
planet = Ball(y=50, width=40, height=40, colour="orange")
moon = Ball(width=12, height=12, colour="moonlight")
moon.orbit(around=planet, width=100, height=30, seconds=6)
scene.add(planet, moon)
scene.play()"""


def main():
    command = " ".join(sys.argv[1:])
    is_greeting_wanted = command == "" or command.startswith("--frame")
    if is_greeting_wanted:
        greet()
    elif command == "colours":
        print_colour_chart()
    elif command in ("help", "--help", "-h"):
        print_help_page()
    else:
        sys.exit(f'There is no command called "{command}". See them all with: ascicle help')


def greet():
    scene = Scene()
    scene.add(make_black_hole())
    print()
    scene.play_small(columns=60, rows=17, below=write_greeting())


def write_greeting():
    pale_blue = 110
    first_scene = "\n".join(paint(line, pale_blue) for line in FIRST_SCENE.splitlines())
    help_command = paint("ascicle help", pale_blue)
    return f"""
  Not even light can escape a black hole. These letters did.

  Your first scene, to save as my_scene.py:

{first_scene}

  Colours, examples and more:  {help_command}
"""


if __name__ == "__main__":
    main()
