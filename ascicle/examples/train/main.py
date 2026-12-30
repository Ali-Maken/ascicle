import random

from ascicle import Scene
from hills import add_hills
from meadow import add_meadow
from sky import add_dusk
from steam_train import make_steam_train
from telegraph import add_telegraph_line
from track import add_track
from woods import add_woods


def main():
    random.seed("train")
    scene = Scene()
    add_dusk(scene)
    add_hills(scene)
    add_woods(scene, y=81)
    add_telegraph_line(scene, y=81)
    add_meadow(scene, y=84)
    add_track(scene, y=82)
    scene.add(make_steam_train(x=5, y=82, layer=4))
    scene.play()


main()
