from ascicle import Particles, Scene


def make_steam():
    return Particles(
        width=56,
        height=8,
        per_second=75,
        lifetime=(3, 5),
        speed_x=(-1, 1),
        speed_y=(-18, -11),
        gravity=2,
        sway=6,
        size=12,
        growth=2,
        thickness=0.17,
        colour="grey",
        pushed_by_mouse=True,
    )


if __name__ == "__main__":
    scene = Scene()
    steam = make_steam()
    steam.y = 80
    scene.add(steam)
    scene.play()
