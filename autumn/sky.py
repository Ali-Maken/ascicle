from ascicle import Backdrop, Scene


def add_dusk(scene):
    scene.add(Backdrop(top="midnight blue", middle=[96], bottom=[131], brightness=0.5))


if __name__ == "__main__":
    scene = Scene()
    add_dusk(scene)
    scene.play()
