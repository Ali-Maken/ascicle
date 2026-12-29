from ascicle import Ball, Group, Particles, Scene, Sprite
from models import cruiser_drawings as drawings
from models.cruiser_wheels import make_wheels

SILVER = [243, 250, 231]


def make_cruiser(x, y, scale=1, layer=0):
    cruiser = Group(x=x, y=y, scale=scale, layer=layer)
    cruiser.add(make_smoke(), make_tail_light(), make_wheels(), make_frame(), make_rider())
    return cruiser


def make_rider():
    rider = Group()
    rider.add(Sprite(drawings.SMALL_HELMET, drawings.LARGE_HELMET, height=14, colour=SILVER))
    rider.add(Sprite(drawings.SMALL_CLOTHES, drawings.LARGE_CLOTHES, height=14, colour=[67, 110, 153]))
    rider.every_frame(breathe)
    return rider


def breathe(rider, scene):
    rider.y = 0.65 * scene.wave(seconds=2) - 0.65


def make_frame():
    frame = Group()
    frame.add(Ball(x=6, y=-1, width=1, height=1, colour="cream", glow=7))
    frame.add(Sprite(drawings.SMALL_ENGINE, drawings.LARGE_ENGINE, height=14, colour=SILVER))
    frame.add(Sprite(drawings.SMALL_TANK, drawings.LARGE_TANK, height=14, colour=[88, 160, 210]))
    frame.every_frame(rock)
    return frame


def rock(frame, scene):
    frame.y = 0.3 * scene.wave(seconds=1.2) - 0.3


def make_tail_light():
    return Particles(x=-11, y=1, per_second=30, lifetime=0.5, speed_x=-20, size=1, colour="red")


def make_smoke():
    smoke = Particles(
        x=-12,
        y=4,
        per_second=0,
        lifetime=(1, 2),
        speed_x=(-13, -9),
        speed_y=(-7, -4),
        size=2.5,
        growth=3,
    )
    smoke.every_frame(puff_now_and_then)
    return smoke


def puff_now_and_then(smoke, scene):
    is_time_for_a_puff = scene.wave(seconds=4) > 0.8
    smoke.per_second = 14 if is_time_for_a_puff else 0


if __name__ == "__main__":
    scene = Scene()
    scene.add(make_cruiser(x=0, y=50, scale=1.8))
    scene.play()
