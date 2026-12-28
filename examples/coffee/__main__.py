from ascicle import Particles, Scene
from examples.coffee.cup import make_cup


def main():
    scene = Scene()
    scene.add(make_cup_of_coffee())
    scene.play()


def make_cup_of_coffee():
    cup = make_cup()
    cup.add(make_steam())
    return cup


def make_steam():
    return Particles(
        width=56,
        height=8,
        per_second=75,
        lifetime=(3, 5),
        speed_x=(-1, 1),
        speed_y=(-18, -11),
        gravity=2,
        sway=6,
        size=12,
        growth=2,
        thickness=0.17,
        colour="grey",
        pushed_by_mouse=True,
    )


main()
