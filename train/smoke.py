from ascicle import Particles, Scene


def make_smoke(x, y):
    smoke = Particles(x=x, y=y, per_second=6, lifetime=(5, 8), speed_x=(-20, -15), speed_y=(-12, -8), gravity=1.4)
    smoke.size = (4, 7)
    smoke.growth = 2.2
    smoke.sway = 1.5
    smoke.thickness = 1.6
    smoke.colour = [60, 103, 146, 188]
    smoke.letters = ".:coeO08"
    smoke.pushed_by_mouse = True
    return smoke


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_smoke(x=50, y=75))
    scene.play()
