from ascicle import Box, Scene, Sprite, slide


def add_track(scene, y):
    scene.add(Box(y=y + 1.3, width=300, height=3.4, colour="grey", flat=True, brightness=0.4, layer=1))
    for x in range(-150, 150, 6):
        sleeper = Sprite("##", "####\n####", x=x, y=y + 1.5, height=2, colour="soft red", flat=True, layer=1)
        slide(sleeper, speed=-25)
        scene.add(sleeper)


if __name__ == "__main__":
    scene = Scene()
    add_track(scene, y=50)
    scene.play()
