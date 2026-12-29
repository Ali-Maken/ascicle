from ascicle import Backdrop, Scene, Stars


def add_dusk(scene):
    scene.add(Backdrop(top="midnight blue", middle=[96], bottom=[96], brightness=0.6))
    scene.add(Stars(count=50, colour=[103]))


if __name__ == "__main__":
    scene = Scene()
    add_dusk(scene)
    scene.play()
