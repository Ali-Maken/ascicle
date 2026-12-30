from ascicle import Backdrop, Scene, Stars


def add_night_sky(scene):
    scene.add(Backdrop(top="midnight blue", bottom="midnight purple", brightness=0.4), Stars(count=90))


if __name__ == "__main__":
    scene = Scene()
    add_night_sky(scene)
    scene.play()
