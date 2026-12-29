import math
import random
from typing import NamedTuple

from ascicle.greeting.bent_light import DISC_END, DISC_START

RINGS = 46
PLACES = 360


class Cloud(NamedTuple):
    born: float
    lifetime: float
    ring: int
    width: int
    place: int
    length: int
    thickness: float


class Gas:
    def __init__(self):
        self.time = 0
        self.chance = random.Random(4)
        self.clouds = [make_cloud(self.chance, born=self.chance.uniform(-8, 0)) for _ in range(260)]
        self.flow(0)

    def flow(self, seconds):
        self.time += seconds
        thin_haze = 0.05
        self.rings = [[thin_haze] * PLACES for _ in range(RINGS)]
        for number, cloud in enumerate(self.clouds):
            has_faded = self.time >= cloud.born + cloud.lifetime
            if has_faded:
                self.clouds[number] = make_cloud(self.chance, born=self.time)
            else:
                add_cloud(self.rings, cloud, age=self.time - cloud.born)

    def thickness_at(self, distance, angle):
        ring = int((distance - DISC_START) / (DISC_END - DISC_START) * RINGS)
        return self.rings[ring][int(angle / (2 * math.pi) * PLACES) % PLACES]


def make_cloud(chance, born):
    return Cloud(
        born,
        lifetime=chance.uniform(4, 10),
        ring=chance.randrange(-3, RINGS),
        width=chance.randint(2, 7),
        place=chance.randrange(PLACES),
        length=chance.randint(12, 90),
        thickness=chance.uniform(0.3, 1.6) ** 2,
    )


def add_cloud(rings, cloud, age):
    thickness = cloud.thickness * swell_and_fade(age / cloud.lifetime)
    along = [swell_and_fade((step + 0.5) / cloud.length) for step in range(cloud.length)]
    for ring in range(max(0, cloud.ring), min(RINGS, cloud.ring + cloud.width)):
        across = swell_and_fade((ring - cloud.ring + 0.5) / cloud.width)
        start = cloud.place + round(turn_of_ring(ring, age) * PLACES)
        for step, softness in enumerate(along, start):
            rings[ring][step % PLACES] += thickness * across * softness


def turn_of_ring(ring, seconds):
    distance = DISC_START + (ring + 0.5) * (DISC_END - DISC_START) / RINGS
    return 7 * seconds * distance**-1.5 / (2 * math.pi)


def swell_and_fade(progress):
    return math.sin(math.pi * progress) ** 2
