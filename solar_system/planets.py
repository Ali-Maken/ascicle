from ascicle import Ball, Group, Ring, orbit


def make_planet(size, colour, sun):
    planet = Group()
    planet.add(Ball(width=size, height=size, colour=colour, grain=0.5, lit_by=sun))
    planet.on_click(send_out_a_ripple)
    return planet


def add_stripes(planet, sun):
    for y, width in [(-7, 19), (-1, 24), (6, 20)]:
        planet.add(Ball(y=y, width=width, height=3, colour="brown", grain=0.5, lit_by=sun))


def add_ring_of_pebbles(planet, sun, scene):
    for number in range(80):
        pebble = Ball(width=3, height=3, colour="cream", lit_by=sun)
        orbit(pebble, around=planet, width=40, height=10, seconds=30, start=number / 80)
        scene.add(pebble)


def send_out_a_ripple(planet, scene):
    ripple = Ring(x=planet.x, y=planet.y, width=20, height=20, thickness=2, colour="teal", layer=5)
    ripple.every_frame(spread)
    scene.add(ripple)


def spread(ripple, scene):
    ripple.scale += 1.5 * scene.seconds
    ripple.brightness -= 0.4 * scene.seconds
    if ripple.brightness < 0.1:
        scene.remove(ripple)
