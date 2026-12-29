import sys

from ascicle import Scene
from ascicle.greeting.atom import make_atom
from ascicle.greeting.colour_chart import paint, print_colour_chart

FIRST_SCENE = """\
from ascicle import Ball, Scene

scene = Scene()
scene.add(Ball(y=50, width=40, height=40, colour="orange"))
scene.play()"""


def main():
    is_chart_wanted = sys.argv[1:] == ["colours"]
    if is_chart_wanted:
        print_colour_chart()
        return

    scene = Scene()
    scene.add(make_atom())
    print()
    scene.play_small(columns=38, rows=15, seconds=5, below=write_greeting())


def write_greeting():
    pale_blue = 110
    first_scene = "\n".join(paint(line, pale_blue) for line in FIRST_SCENE.splitlines())
    colours_command = paint("python -m ascicle colours", pale_blue)
    return f"""
  Everything is made of atoms. Here, everything is made of letters.

  Your first scene, to save as my_scene.py:

{first_scene}

  See the colours:  {colours_command}
"""


main()
