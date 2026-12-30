from ascicle import Scene, Stars
from jupiter import make_jupiter
from milky_way import make_milky_way
from planet import make_planet
from saturn import make_saturn
from sun import make_sun

CRATERS = ".,:;coO0@"
CLOUDS = ".-~=szS8@"
OCEANS = ".-~=wW%#@"


def main():
    scene = Scene()
    scene.add(Stars(count=200, layer=-3))
    scene.add(make_milky_way())
    sun = make_sun(x=0, y=50)
    mercury = make_planet(size=6, colour="grey", sun=sun, letters=CRATERS)
    venus = make_planet(size=11, colour="pink", sun=sun, letters=CLOUDS)
    earth = make_planet(size=15, colour=[18, 26, 33, 39, 71, 114, 75], sun=sun, letters=OCEANS)
    moon = make_planet(size=4, colour="white", sun=sun, letters=CRATERS)
    mars = make_planet(size=10, colour="red", sun=sun, letters=CRATERS)
    jupiter = make_jupiter(sun)
    saturn = make_saturn(sun)

    mercury.orbit(around=sun, width=46, height=18, seconds=16, start=0.2)
    venus.orbit(around=sun, width=66, height=28, seconds=24, start=0.95)
    earth.orbit(around=sun, width=90, height=40, seconds=35, start=0.55)
    moon.orbit(around=earth, width=28, height=12, seconds=10, start=0.8)
    mars.orbit(around=sun, width=100, height=46, seconds=50, start=0.87)
    jupiter.orbit(around=sun, width=116, height=52, seconds=70, start=0.35)
    saturn.orbit(around=sun, width=130, height=58, seconds=100, start=0.1)
    scene.add(sun, mercury, venus, earth, moon, mars, jupiter, saturn)
    scene.play()


main()
