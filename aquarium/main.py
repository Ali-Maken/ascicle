from ascicle import Scene
from big_fish import make_big_fish
from bubbles import add_bubbles
from plants import add_plants
from seabed import add_seabed
from small_fish import add_small_fish
from water import add_water


def main():
    scene = Scene()
    add_water(scene)
    add_seabed(scene)
    add_plants(scene)
    add_bubbles(scene)
    add_small_fish(scene)
    scene.add(make_big_fish(x=-45, y=62, colour="orange", speed=6))
    scene.add(make_big_fish(x=38, y=47, colour="yellow", speed=-4))
    scene.play()


main()
