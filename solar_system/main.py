from ascicle import Ball, Scene, Stars, orbit
from planets import add_ring_of_pebbles, add_stripes, make_planet


def main():
    scene = Scene()
    scene.add(Stars(count=200, layer=-3))
    add_milky_way(scene)
    sun = Ball(y=50, width=24, height=24, colour="fire", flat=True, brightness=0.7, grain=0.3, glow=30)
    sun_centre = Ball(y=50, width=15, height=15, colour="fire", flat=True, grain=0.3, glow=6)
    mercury = make_planet(size=6, colour="grey", sun=sun)
    venus = make_planet(size=11, colour="pink", sun=sun)
    earth = make_planet(size=15, colour=[18, 26, 33, 39, 71, 114, 75], sun=sun)
    moon = make_planet(size=4, colour="white", sun=sun)
    mars = make_planet(size=10, colour="red", sun=sun)
    jupiter = make_planet(size=25, colour="cream", sun=sun)
    saturn = make_planet(size=17, colour=[94, 136, 179, 222, 229], sun=sun)
    add_stripes(jupiter, sun)

    orbit(mercury, around=sun, width=46, height=18, seconds=16, start=0.2)
    orbit(venus, around=sun, width=66, height=28, seconds=24, start=0.95)
    orbit(earth, around=sun, width=90, height=40, seconds=35, start=0.55)
    orbit(moon, around=earth, width=28, height=12, seconds=10, start=0.8)
    orbit(mars, around=sun, width=100, height=46, seconds=50, start=0.87)
    orbit(jupiter, around=sun, width=116, height=52, seconds=70, start=0.35)
    orbit(saturn, around=sun, width=130, height=58, seconds=100, start=0.1)
    scene.add(sun, sun_centre, mercury, venus, earth, moon, mars, jupiter, saturn)
    add_ring_of_pebbles(saturn, sun, scene)
    scene.play()


def add_milky_way(scene):
    for x, y in [(-80, 77), (-48, 66), (-16, 55), (16, 45), (48, 34), (80, 23)]:
        fog = Ball(x=x, y=y, width=40, height=18, colour="purple", brightness=0.3, grain=1, glow=20, layer=-2)
        scene.add(fog)


main()
