from ascicle import Ball, Scene


def make_moon(x, y, size=14, glow=36, flat=False):
    return Ball(x=x, y=y, width=size, height=size, colour="moonlight", glow=glow, flat=flat)


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_moon(x=0, y=50))
    scene.play()
