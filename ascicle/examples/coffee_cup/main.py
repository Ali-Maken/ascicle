from ascicle import Scene
from cup import make_cup
from steam import make_steam


def main():
    scene = Scene()
    cup = make_cup()
    cup.add(make_steam())
    scene.add(cup)
    scene.play()


main()
