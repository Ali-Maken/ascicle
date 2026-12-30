import random

from ascicle import Scene
from ascicle.examples.shared.moon import make_moon
from birds import add_birds
from clouds import add_clouds
from far_hills import make_far_hills
from lake import add_lake
from rain import add_light_rain
from shore import add_shore
from sky import add_dusk
from snowy_mountain import make_snowy_mountain


def main():
    random.seed("mountains")
    scene = Scene()
    add_dusk(scene)
    scene.add(make_moon(x=-45, y=13, size=9, glow=40, flat=True))
    add_clouds(scene)
    add_birds(scene)
    add_lake(scene, moon_x=-45)
    scene.add(make_far_hills(y=64))
    scene.add(make_snowy_mountain(x=0, y=64))
    add_shore(scene)
    add_light_rain(scene)
    scene.play()


main()
