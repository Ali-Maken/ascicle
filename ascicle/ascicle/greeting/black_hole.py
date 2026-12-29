import math
from functools import lru_cache

from ascicle import Drawn, Scene
from ascicle.greeting.bent_light import find_glowing_gas
from ascicle.greeting.gas import Gas

LEANING = math.radians(-10)
UNITS_PER_STEP = 4.4
WHITE_HOT = ["midnight red", "dark red", "red", "orange", 208, 215, 222, 230, 231]


def make_black_hole(x=0, y=50, scale=1):
    gas = Gas()

    def light_at(x, y):
        glowing = find_gas_behind(x, y)
        if not glowing:
            return 0

        light = 0
        for glow in glowing:
            light += glow.light * gas.thickness_at(glow.distance, glow.angle)
        return min(1, 1.25 * light**0.15)

    def flow(black_hole, scene):
        gas.flow(scene.pace * scene.seconds)

    letters = ".:-~=+i1tzx0$#8B@"
    black_hole = Drawn(light_at, x=x, y=y, width=180, height=100, scale=scale, colour=WHITE_HOT, letters=letters)
    black_hole.every_frame(flow)
    return black_hole


@lru_cache(maxsize=500_000)
def find_gas_behind(x, y):
    right = (x * math.cos(LEANING) + y * math.sin(LEANING)) / UNITS_PER_STEP
    up = (x * math.sin(LEANING) - y * math.cos(LEANING)) / UNITS_PER_STEP
    return find_glowing_gas(right, up)


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_black_hole())
    scene.play()
