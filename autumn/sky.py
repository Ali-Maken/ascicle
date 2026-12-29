from ascicle import Backdrop, Scene


def add_dusk(scene):
    scene.add(Backdrop(top="midnight blue", middle="soft purple", bottom=[131], brightness=0.5))


if __name__ == "__main__":
    scene = Scene()
    add_dusk(scene)
    scene.play()
