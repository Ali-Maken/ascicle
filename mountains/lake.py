import math

from ascicle import Box, Drawn, Scene


def add_lake(scene, moon_x):
    middle, height = 83, 34

    def shine(x, y):
        from_shore = y + height / 2
        is_in_the_moonlight = abs(x - moon_x) < 4 + from_shore / 4
        moonlight = shine_on_waves(x, y, scene.time) if is_in_the_moonlight else 0
        return shine_around_the_mouse(x, y + middle, scene) or moonlight

    scene.add(Box(y=82, width=300, height=36, colour="sea blue", flat=True, brightness=0.45, letters=" -~=", grain=0.4))
    scene.add(Drawn(shine, y=middle, width=300, height=height, colour=[110, 189], layer=1))


def shine_around_the_mouse(x, y, scene):
    distance = math.hypot(x - scene.mouse.x, 2 * (y - scene.mouse.y))
    is_near_the_mouse = scene.mouse.y > 64 and distance < 34
    is_on_a_ripple = math.sin(distance / 1.8 - scene.time * 3) > 0.4
    return 0.6 - distance / 80 if is_near_the_mouse and is_on_a_ripple else 0


def shine_on_waves(x, y, time):
    waves = math.sin(x / 3 + y * 2 + time) + math.sin(x / 8 - y * 3 - time * 0.6)
    is_on_a_crest = waves > 0.4
    return 0.6 if is_on_a_crest else 0


if __name__ == "__main__":
    scene = Scene()
    add_lake(scene, moon_x=0)
    scene.play()
