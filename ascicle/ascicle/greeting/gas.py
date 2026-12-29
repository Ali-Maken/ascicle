import math
import random

from ascicle.greeting.bent_light import DISC_END, DISC_START

RINGS = 46
PLACES = 256


class Gas:
    def __init__(self):
        same_every_time = random.Random(4)
        self.rings = [make_ring(same_every_time) for _ in range(RINGS)]
        self.turned = [0] * RINGS

    def flow(self, seconds):
        for number in range(RINGS):
            distance = DISC_START + (number + 0.5) * (DISC_END - DISC_START) / RINGS
            self.turned[number] += 7 * seconds * distance**-1.5

    def thickness_at(self, distance, angle):
        number = int((distance - DISC_START) / (DISC_END - DISC_START) * RINGS)
        place = int((angle - self.turned[number]) / (2 * math.pi) * PLACES)
        return self.rings[number][place % PLACES]


def make_ring(chance):
    density = chance.uniform(0.2, 1.4)
    waves = [(chance.randint(1, 9), chance.uniform(0, 6), chance.uniform(0, 0.3)) for _ in range(5)]
    return [density * max(0.1, 0.75 + add_waves(waves, place)) ** 2 for place in range(PLACES)]


def add_waves(waves, place):
    angle = place / PLACES * 2 * math.pi
    return sum(height * math.sin(count * angle + start) for count, start, height in waves)
