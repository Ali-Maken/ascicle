from ascicle import Scene
from ascicle.examples.shared.moon import make_moon
from buildings import add_buildings
from cruiser import make_cruiser
from highway import make_highway
from sky import add_night_sky
from water import add_water


def main():
    scene = Scene()
    add_night_sky(scene)
    scene.add(make_moon(x=48, y=17))
    add_buildings(scene)
    add_water(scene, moon_x=48)
    scene.add(make_highway(y=94, layer=4))
    add_bike(scene)
    scene.play()


def add_bike(scene):
    bike = make_cruiser(x=-42, y=89.3, scale=0.8, layer=5)
    bike.every_frame(speed_up_while_the_mouse_is_held)
    scene.add(bike)


def speed_up_while_the_mouse_is_held(bike, scene):
    if scene.mouse.is_down:
        scene.pace = min(3, scene.pace + 2 * scene.seconds)
    else:
        scene.pace = max(1, scene.pace - scene.seconds)


main()
