from ascicle import Backdrop, Scene


def add_dusk(scene):
    scene.add(Backdrop(top="midnight blue", middle=[67], bottom=[67], brightness=0.6))


if __name__ == "__main__":
    scene = Scene()
    add_dusk(scene)
    scene.play()
