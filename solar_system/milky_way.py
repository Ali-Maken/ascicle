import math
import random

from ascicle import Canvas, Drawn, Scene


def make_milky_way():
    milky_way = Canvas(y=50, layer=-4)
    dusty_cream = [95, 138, 180, 223]
    glow = Drawn(find_starlight, width=240, height=130, colour=dusty_cream, letters=".,:;", grain=0.8, still=True)
    milky_way.add(glow)
    add_tiny_stars(milky_way)
    return milky_way


def add_tiny_stars(milky_way):
    for _ in range(9000):
        x, y = random.uniform(-110, 110), random.uniform(-65, 65)
        is_crowded_here = random.random() < find_starlight(x, y)
        if is_crowded_here:
            letter = random.choice(".......:+")
            colour = random.choice(["haze", "pale haze", "cream"])
            milky_way.write(letter, x, y, colour)


def find_starlight(x, y):
    below_the_middle = y + 0.35 * x
    bright_centre = fade_away(x - 58, width=28)
    band = fade_away(below_the_middle, width=9 + 7 * bright_centre)
    return band * (0.35 + 0.3 * bright_centre) * (1 - find_dust(x, below_the_middle))


def find_dust(x, below_the_middle):
    lane = 2.5 * math.sin(x / 13) + 1.5 * math.sin(x / 5)
    return 0.95 * fade_away(below_the_middle - lane, width=3 + 1.5 * math.sin(x / 9))


def fade_away(distance, width):
    return math.exp(-((distance / width) ** 2))


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_milky_way())
    scene.play()
