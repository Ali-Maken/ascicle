import random

from ascicle import Ring, Scene, Sprite


def add_light_rain(scene):
    for _ in range(9):
        drop = Sprite("|", "|\n|\n|", height=2.6, colour="pale blue", flat=True, layer=1)
        return_to_the_sky(drop, scene)
        drop.y = random.uniform(scene.top, 60)
        drop.every_frame(fall)
        scene.add(drop)


def return_to_the_sky(drop, scene):
    drop.x = random.uniform(scene.left, scene.right)
    drop.y = scene.top - random.uniform(0, 60)
    drop.landing_y = random.uniform(70, 97)


def fall(drop, scene):
    drop.y += 60 * scene.seconds
    has_landed = drop.y > drop.landing_y
    if has_landed:
        add_ripple(scene, drop.x, drop.landing_y)
        return_to_the_sky(drop, scene)


def add_ripple(scene, x, y):
    ripple = Ring(x=x, y=y, width=3, height=1, thickness=1.5, colour=[153], flat=True, brightness=0.8, layer=1)
    ripple.every_frame(spread)
    scene.add(ripple)


def spread(ripple, scene):
    ripple.width += 12 * scene.seconds
    ripple.height = ripple.width / 2.5
    ripple.brightness -= 0.3 * scene.seconds
    has_faded = ripple.brightness < 0.2
    if has_faded:
        scene.remove(ripple)


if __name__ == "__main__":
    scene = Scene()
    add_light_rain(scene)
    scene.play()
