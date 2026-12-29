import sys

from ascicle import Scene
from ascicle.greeting.black_hole import make_black_hole
from ascicle.greeting.colour_chart import paint, print_colour_chart

FIRST_SCENE = """\
from ascicle import Ball, Scene, orbit

scene = Scene()
planet = Ball(y=50, width=40, height=40, colour="orange")
moon = Ball(width=12, height=12, colour="moonlight")
orbit(moon, around=planet, width=100, height=30, seconds=6)
scene.add(planet, moon)
scene.play()"""


def main():
    is_chart_wanted = sys.argv[1:] == ["colours"]
    if is_chart_wanted:
        print_colour_chart()
        return

    scene = Scene()
    scene.add(make_black_hole())
    print()
    scene.play_small(columns=60, rows=17, below=write_greeting())


def write_greeting():
    pale_blue = 110
    first_scene = "\n".join(paint(line, pale_blue) for line in FIRST_SCENE.splitlines())
    colours_command = paint("python -m ascicle colours", pale_blue)
    return f"""
  Not even light can escape a black hole. These letters did.

  Your first scene, to save as my_scene.py:

{first_scene}

  See the colours:  {colours_command}
"""


main()
