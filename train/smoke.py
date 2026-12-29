import random

from ascicle import Ball, Group, Scene


def make_smoke(x, y, scale=1, layer=0):
    smoke = Group(x=x, y=y, scale=scale, layer=layer)
    smoke.y_on_screen = y
    smoke.scale_on_screen = scale
    smoke.puffs = [make_puff(age=number / 26) for number in range(26)]
    smoke.add(*smoke.puffs)
    smoke.every_frame(part_around_the_mouse)
    return smoke


def make_puff(age):
    puff = Ball(colour=[60, 103, 146, 188], flat=True, letters=".:coeO08", grain=0.4)
    puff.age = age
    puff.fluffiness = random.uniform(0.7, 1.3)
    puff.pushed = 0
    puff.every_frame(rise_and_fade)
    return puff


def rise_and_fade(puff, scene):
    puff.age += scene.pace * scene.seconds / 7
    has_faded = puff.age > 1
    if has_faded:
        puff.age -= 1
        puff.pushed = 0
    sway = 2 * puff.age * scene.wave(seconds=5, delay=puff.age * 12)
    puff.x = -100 * puff.age
    puff.y = sway - 40 * puff.age**0.7 + puff.pushed
    puff.width = 5 + 34 * puff.age * (1 - puff.age) * puff.fluffiness
    puff.height = puff.width * 0.7
    puff.brightness = 0.95 - 0.6 * puff.age


def part_around_the_mouse(smoke, scene):
    mouse_y = (scene.mouse.y - smoke.y_on_screen) / smoke.scale_on_screen
    for puff in smoke.puffs:
        if scene.mouse.is_near(puff, distance=18):
            away = 1 if puff.y > mouse_y else -1
            puff.pushed += 25 * away * scene.seconds


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_smoke(x=50, y=75))
    scene.play()
