from ascicle import Ball, Scene


def make_moon(x, y):
    return Ball(x=x, y=y, width=14, height=14, colour="moonlight", glow=36)


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_moon(x=0, y=50))
    scene.play()
