import cruiser_drawings as drawings
from ascicle import Ball, Group, Particles, Scene, Sprite
from cruiser_wheels import make_wheels

SILVER = [243, 250, 231]


def make_cruiser(x, y, scale=1, layer=0):
    cruiser = Group(x=x, y=y, scale=scale, layer=layer)
    cruiser.add(make_smoke(), make_wheels(), make_bike_and_rider())
    return cruiser


def make_bike_and_rider():
    bike_and_rider = Group()
    bike_and_rider.add(make_tail_light(), make_frame(), make_rider())
    bike_and_rider.every_frame(ride_softly)
    return bike_and_rider


def ride_softly(bike_and_rider, scene):
    rise = max(0, scene.wave(seconds=5))
    bike_and_rider.y = -1.3 * rise**2


def make_rider():
    rider = Group()
    rider.add(Sprite(drawings.SMALL_HELMET, drawings.LARGE_HELMET, height=14, colour=SILVER))
    rider.add(Sprite(drawings.SMALL_CLOTHES, drawings.LARGE_CLOTHES, height=14, colour=[67, 110, 153]))
    return rider


def make_frame():
    frame = Group()
    frame.add(Ball(x=6, y=-1, width=1, height=1, colour="cream", glow=7))
    frame.add(Sprite(drawings.SMALL_ENGINE, drawings.LARGE_ENGINE, height=14, colour=SILVER))
    frame.add(Sprite(drawings.SMALL_TANK, drawings.LARGE_TANK, height=14, colour=[88, 160, 210]))
    return frame


def make_tail_light():
    return Particles(x=-11, y=0, per_second=30, lifetime=0.5, speed_x=-20, size=1, colour="red")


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
