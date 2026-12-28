import math
import random
from dataclasses import dataclass, replace

from ascicle.things import Thing


@dataclass(frozen=True)
class Particle:
    x: float
    y: float
    speed_x: float
    speed_y: float
    size: float
    lifetime: float
    age: float = 0


class Particles(Thing):
    def __init__(
        self,
        x=0,
        y=0,
        width=0,
        height=0,
        per_second=20,
        lifetime=2,
        speed_x=0,
        speed_y=0,
        gravity=0,
        sway=0,
        size=4,
        growth=0,
        thickness=0.2,
        colour="grey",
        layer=0,
    ):
        super().__init__(x, y, layer)
        self.width = width
        self.height = height
        self.per_second = per_second
        self.lifetime = lifetime
        self.speed_x = speed_x
        self.speed_y = speed_y
        self.gravity = gravity
        self.sway = sway
        self.size = size
        self.growth = growth
        self.thickness = thickness
        self.colour = colour
        self.alive = []
        self.births_due = 0
        self.is_flowing = False

    def flow(self, place, seconds):
        if not self.is_flowing:
            self.fill_with_earlier_particles(place)
        self.give_birth(place, seconds)
        self.alive = move_particles(self.alive, self, place.scale, seconds)

    def fill_with_earlier_particles(self, place):
        self.is_flowing = True
        longest_lifetime = max(self.lifetime) if isinstance(self.lifetime, tuple) else self.lifetime
        for _ in range(60):
            self.flow(place, longest_lifetime / 60)

    def give_birth(self, place, seconds):
        self.births_due += self.per_second * seconds
        births = int(self.births_due)
        self.births_due -= births
        self.alive = self.alive + [new_particle(self, place) for _ in range(births)]


def new_particle(source, place):
    direction = -1 if place.flipped else 1
    return Particle(
        x=place.x + random.uniform(-0.5, 0.5) * source.width * place.scale,
        y=place.y + random.uniform(-0.5, 0.5) * source.height * place.scale,
        speed_x=pick_value(source.speed_x) * place.scale * direction,
        speed_y=pick_value(source.speed_y) * place.scale,
        size=pick_value(source.size) * place.scale,
        lifetime=pick_value(source.lifetime),
    )


def pick_value(value):
    if isinstance(value, tuple):
        return random.uniform(*value)
    return value


def move_particles(particles, source, scale, seconds):
    moved_particles = []
    for particle in particles:
        moved = move_particle(particle, source, scale, seconds)
        is_alive = moved.age < moved.lifetime
        if is_alive:
            moved_particles.append(moved)
    return moved_particles


def move_particle(particle, source, scale, seconds):
    sway = source.sway * scale * math.cos(particle.age * 2)
    return replace(
        particle,
        x=particle.x + (particle.speed_x + sway) * seconds,
        y=particle.y + particle.speed_y * seconds,
        speed_x=particle.speed_x * math.exp(-seconds),
        speed_y=particle.speed_y * math.exp(-0.35 * seconds) + source.gravity * scale * seconds,
        size=particle.size + source.growth * scale * seconds,
        age=particle.age + seconds,
    )
