from ascicle import Ball, Group, Ring, Scene, Stars


def main():
    scene = Scene()
    scene.add(Stars(count=200, layer=-3))
    add_milky_way(scene)
    sun = Ball(y=50, width=24, height=24, colour="fire", flat=True, brightness=0.7, grain=0.3, glow=30)
    sun_centre = Ball(y=50, width=15, height=15, colour="fire", flat=True, grain=0.3, glow=6)
    mercury = make_planet(size=6, colour="grey", sun=sun)
    venus = make_planet(size=11, colour="pink", sun=sun)
    earth = make_planet(size=15, colour="earth", sun=sun)
    moon = make_planet(size=4, colour="white", sun=sun)
    mars = make_planet(size=10, colour="red", sun=sun)
    jupiter = make_planet(size=25, colour="cream", sun=sun)
    saturn = make_planet(size=17, colour=[94, 136, 179, 222, 229], sun=sun)
    add_stripes(jupiter, sun)

    mercury.orbit(around=sun, width=46, height=18, seconds=16, start=0.2)
    venus.orbit(around=sun, width=66, height=28, seconds=24, start=0.95)
    earth.orbit(around=sun, width=90, height=40, seconds=35, start=0.55)
    moon.orbit(around=earth, width=28, height=12, seconds=10, start=0.8)
    mars.orbit(around=sun, width=100, height=46, seconds=50, start=0.87)
    jupiter.orbit(around=sun, width=116, height=52, seconds=70, start=0.35)
    saturn.orbit(around=sun, width=130, height=58, seconds=100, start=0.1)
    scene.add(sun, sun_centre, mercury, venus, earth, moon, mars, jupiter, saturn)
    add_ring_of_pebbles(saturn, sun, scene)
    scene.play()


def add_milky_way(scene):
    for x, y in [(-80, 77), (-48, 66), (-16, 55), (16, 45), (48, 34), (80, 23)]:
        fog = Ball(x=x, y=y, width=40, height=18, colour="purple", brightness=0.3, grain=1, glow=20, layer=-2)
        scene.add(fog)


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
        pebble.orbit(around=planet, width=40, height=10, seconds=30, start=number / 80)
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


main()
