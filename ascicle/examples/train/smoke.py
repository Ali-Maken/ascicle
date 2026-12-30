from ascicle import Particles, Scene


def make_smoke(x, y):
    return Particles(
        x=x,
        y=y,
        per_second=6,
        lifetime=(5, 8),
        speed_x=(-20, -15),
        speed_y=(-12, -8),
        gravity=1.4,
        sway=1.5,
        size=(4, 7),
        growth=2.2,
        thickness=1.6,
        colour=[60, 103, 146, 188],
        pushed_by_mouse=True,
        letters=".:coeO08",
    )


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_smoke(x=50, y=75))
    scene.play()
