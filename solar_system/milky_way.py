from ascicle import Ball, Scene


def add_milky_way(scene):
    for x, y in [(-80, 77), (-48, 66), (-16, 55), (16, 45), (48, 34), (80, 23)]:
        fog = Ball(x=x, y=y, width=40, height=18, colour="purple", brightness=0.3, grain=1, glow=20, layer=-2)
        scene.add(fog)


if __name__ == "__main__":
    scene = Scene()
    add_milky_way(scene)
    scene.play()
