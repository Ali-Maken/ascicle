from ascicle import Scene, Sprite, slide

WINGS_UP = [r"\v/", r"""
\\   //
 \\_//
   v
"""]
WINGS_DOWN = ["-v-", r"""

.--v--.
/     \
"""]


def add_birds(scene):
    for x, y in [(30, 35), (37, 31), (44, 27), (52, 31), (60, 36)]:
        bird = make_bird(x, y, layer=1)
        slide(bird, speed=2)
        scene.add(bird)


def make_bird(x, y, scale=1, layer=0):
    bird = Sprite(*WINGS_UP, x=x, y=y, scale=scale, height=2.6, colour="cream", flat=True, layer=layer)
    bird.delay = x / 10
    bird.every_frame(flap)
    return bird


def flap(bird, scene):
    are_wings_up = scene.wave(seconds=1.6, delay=bird.delay) > 0
    bird.versions = WINGS_UP if are_wings_up else WINGS_DOWN


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_bird(x=0, y=50, scale=5))
    scene.play()
