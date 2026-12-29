import math

from ascicle import Box, Drawn, Scene


def add_lake(scene, moon_x):
    def shine(x, y):
        distance = math.hypot(x - scene.mouse.x, 2 * (y + 83 - scene.mouse.y))
        is_near_the_mouse = scene.mouse.y > 64 and distance < 34
        is_on_a_ripple = math.sin(distance / 1.8 - scene.time * 3) > 0.4
        if is_near_the_mouse and is_on_a_ripple:
            return 0.6 - distance / 80

        is_in_the_moonlight = abs(x - moon_x) < 4 + (y + 17) / 4
        waves = math.sin(x / 3 + y * 2 + scene.time) + math.sin(x / 8 - y * 3 - scene.time * 0.6)
        return 0.6 if is_in_the_moonlight and waves > 0.4 else 0

    scene.add(Box(y=82, width=300, height=36, colour=[24], flat=True, brightness=0.45, letters=" -~=", grain=0.4))
    scene.add(Drawn(shine, y=83, width=300, height=34, colour=[110, 189], layer=1))


if __name__ == "__main__":
    scene = Scene()
    add_lake(scene, moon_x=0)
    scene.play()
