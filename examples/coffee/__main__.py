from ascicle import Scene
from examples.coffee.cup import make_cup


def main():
    scene = Scene()
    scene.add(make_cup())
    scene.play()


main()
