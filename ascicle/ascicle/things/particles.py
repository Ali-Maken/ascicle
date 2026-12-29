import itertools
import math
import random
from dataclasses import dataclass, replace

from ascicle.picture.colours import check_colour
from ascicle.picture.light import fade_towards_edge
from ascicle.things.corners import find_box_corners
from ascicle.things.mistakes import check_letters, check_range, check_single_numbers
from ascicle.things.thing import Thing
from ascicle.tools.place import turn_point


@dataclass(frozen=True)
class Particle:
    x: float
    y: float
    speed_x: float
    speed_y: float
    size: float
    lifetime: float
    age: float = 0
    wind_x: float = 0
    wind_y: float = 0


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
        thickness=1,
        colour="grey",
        pushed_by_mouse=False,
        layer=0,
        letters=None,
    ):
        check_colour(colour)
        check_single_numbers(width=width, height=height, per_second=per_second)
        check_single_numbers(gravity=gravity, sway=sway, growth=growth, thickness=thickness)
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
        self.pushed_by_mouse = pushed_by_mouse
        self.letters = letters
        self.alive = []
        self.births_due = 0
        self.is_flowing = False
        check_letters_and_ranges(self)

    def find_outline(self):
        return find_box_corners(self.width, self.height)

    def flow(self, place, seconds, mouse_path):
        check_letters_and_ranges(self)
        if not self.is_flowing:
            self.fill_with_earlier_particles(place)
        self.give_birth(place, seconds)
        if self.pushed_by_mouse:
            self.alive = push_particles(self.alive, mouse_path, place.scale)
        self.alive = move_particles(self.alive, self, place.scale, seconds)

    def fill_with_earlier_particles(self, place):
        self.is_flowing = True
        longest_lifetime = max(self.lifetime) if isinstance(self.lifetime, tuple) else self.lifetime
        for _ in range(60):
            self.give_birth(place, longest_lifetime / 60)
            self.alive = move_particles(self.alive, self, place.scale, longest_lifetime / 60)

    def give_birth(self, place, seconds):
        self.births_due += self.per_second * seconds
        births = int(self.births_due)
        self.births_due -= births
        self.alive = self.alive + [new_particle(self, place) for _ in range(births)]


def check_letters_and_ranges(particles):
    if particles.letters is not None:
        check_letters(particles.letters)
    check_range("lifetime", particles.lifetime)
    check_range("speed_x", particles.speed_x)
    check_range("speed_y", particles.speed_y)
    check_range("size", particles.size)


def new_particle(source, place):
    direction = -1 if place.flipped else 1
    right = random.uniform(-0.5, 0.5) * source.width * place.scale
    down = random.uniform(-0.5, 0.5) * source.height * place.scale
    right, down = turn_point(right, down, place.angle)
    speed_x = pick_value(source.speed_x) * place.scale * direction
    speed_y = pick_value(source.speed_y) * place.scale
    speed_x, speed_y = turn_point(speed_x, speed_y, place.angle)
    return Particle(
        x=place.x + right,
        y=place.y + down,
        speed_x=speed_x,
        speed_y=speed_y,
        size=pick_value(source.size) * place.scale,
        lifetime=pick_value(source.lifetime),
    )


def pick_value(value):
    is_range = isinstance(value, tuple)
    if is_range:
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
    wind_left = math.exp(-seconds)
    return replace(
        particle,
        x=particle.x + (particle.speed_x + particle.wind_x + sway) * seconds,
        y=particle.y + (particle.speed_y + particle.wind_y) * seconds,
        speed_y=particle.speed_y + source.gravity * scale * seconds,
        size=particle.size + source.growth * scale * seconds,
        age=particle.age + seconds,
        wind_x=particle.wind_x * wind_left,
        wind_y=particle.wind_y * wind_left,
    )


def push_particles(particles, mouse_path, scale):
    for start, end in itertools.pairwise(mouse_path):
        particles = [push_particle(particle, start, end, scale) for particle in particles]
    return particles


def push_particle(particle, start, end, scale):
    start_x, start_y = start
    end_x, end_y = end
    reach = 18 * scale
    distance = math.hypot(particle.x - end_x, particle.y - end_y) / reach
    is_out_of_reach = distance >= 1
    if is_out_of_reach:
        return particle

    push = 3 * fade_towards_edge(distance)
    strongest_push = 10 * scale
    wind_x = particle.wind_x + push * limit(end_x - start_x, strongest_push)
    wind_y = particle.wind_y + push * limit(end_y - start_y, strongest_push)
    return replace(particle, wind_x=wind_x, wind_y=wind_without_turning_back(wind_y, particle.speed_y))


def limit(movement, largest):
    return max(-largest, min(movement, largest))


def wind_without_turning_back(wind_y, speed_y):
    is_rising = speed_y < 0
    is_falling = speed_y > 0
    if is_rising:
        return min(wind_y, -speed_y)
    if is_falling:
        return max(wind_y, -speed_y)
    return wind_y
