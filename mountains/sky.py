from ascicle import Backdrop, Scene


def add_dusk(scene):
    scene.add(Backdrop(top="midnight blue", middle="soft blue", bottom="soft blue", brightness=0.6))


if __name__ == "__main__":
    scene = Scene()
    add_dusk(scene)
    scene.play()
