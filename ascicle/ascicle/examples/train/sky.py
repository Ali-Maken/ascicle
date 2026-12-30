from ascicle import Backdrop, Scene, Stars


def add_dusk(scene):
    scene.add(Backdrop(top="midnight blue", middle="soft purple", bottom="soft purple", brightness=0.6))
    scene.add(Stars(count=50, colour="pale haze"))


if __name__ == "__main__":
    scene = Scene()
    add_dusk(scene)
    scene.play()
