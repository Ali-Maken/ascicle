from ascicle import Box, Scene


def add_ground(scene, horizon):
    add_meadow(scene, top=horizon, height=8, colour=[59], brightness=0.4)
    add_meadow(scene, top=horizon + 8, height=12, colour=[58], brightness=0.5)
    add_meadow(scene, top=horizon + 20, height=20, colour=[58], brightness=0.6)


def add_meadow(scene, top, height, colour, brightness):
    meadow = Box(y=top + height / 2, width=400, height=height, colour=colour, flat=True, brightness=brightness)
    meadow.letters = ".,'\";"
    meadow.grain = 0.8
    scene.add(meadow)


if __name__ == "__main__":
    scene = Scene()
    add_ground(scene, horizon=60)
    scene.play()
