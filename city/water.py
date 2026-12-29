from ascicle import Box, Particles, Scene


def add_water(scene, moon_x):
    water = Box(y=88, width=400, height=30, colour="midnight blue", flat=True, brightness=0.4)
    moonlight = Particles(
        x=moon_x,
        y=81,
        width=12,
        height=12,
        per_second=30,
        size=1.5,
        thickness=0.5,
        colour="moonlight",
        layer=2,
    )
    scene.add(water, moonlight)


if __name__ == "__main__":
    scene = Scene()
    add_water(scene, moon_x=0)
    scene.play()
