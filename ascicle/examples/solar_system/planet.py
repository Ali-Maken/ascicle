from ascicle import Ball, Group, Ring, Scene
from sun import make_sun


def make_planet(size, colour, sun, letters):
    planet = Group()
    planet.add(Ball(width=size, height=size, colour=colour, grain=0.7, lit_by=sun, letters=letters))
    planet.on_click(send_out_a_ripple)
    return planet


def send_out_a_ripple(planet, scene):
    ripple = Ring(x=planet.x, y=planet.y, width=20, height=20, thickness=2, colour="teal", layer=5)
    ripple.every_frame(spread)
    scene.add(ripple)


def spread(ripple, scene):
    ripple.scale += 1.5 * scene.seconds
    ripple.brightness -= 0.4 * scene.seconds
    if ripple.brightness < 0.1:
        scene.remove(ripple)


if __name__ == "__main__":
    scene = Scene()
    sun = make_sun(x=-60, y=20, scale=0.5)
    planet = make_planet(size=40, colour="red", sun=sun, letters=".,:;coO0@")
    planet.y = 50
    scene.add(sun, planet)
    scene.play()
