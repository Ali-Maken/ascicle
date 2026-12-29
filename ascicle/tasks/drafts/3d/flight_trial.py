"""Throwaway: fly between 3D towers, faces drawn as today's flat polygons, far to near."""
import math, random
from ascicle import Backdrop, Polygon, Scene, Stars, Box

random.seed(4)
LENS = 90
TOWERS = [(side * random.uniform(22, 130), z, random.uniform(14, 26), random.uniform(20, 95)) for z in range(20, 420, 20) for side in (-1, 1)]


def project(x, y, z, eye):
    ex, ey, ez, turn = eye
    dx, dz = x - ex, z - ez
    rx = dx * math.cos(turn) - dz * math.sin(turn)
    rz = dx * math.sin(turn) + dz * math.cos(turn)
    return (rx * LENS / rz, 50 + (y - ey) * LENS / rz, rz) if rz > 3 else None


def face(corners, eye, bright, colour, outline):
    spots = [project(*c, eye) for c in corners]
    if None in spots:
        return None
    cx = sum(s[0] for s in spots) / len(spots)
    cy = sum(s[1] for s in spots) / len(spots)
    p = Polygon([(x - cx, y - cy) for x, y, _ in spots], x=cx, y=cy, flat=True, brightness=bright, colour=colour, outline=outline)
    return p


def fly(ground, scene):
    for old in ground.old:
        scene.remove(old)
    ground.old = []
    t = scene.time
    eye = (10 * math.sin(t / 3), -28, t * 12 % 20, 0.12 * math.sin(t / 4))
    order = sorted(TOWERS, key=lambda b: -b[1])
    for n, (x, z, w, h) in enumerate(order):
        far = min(1, z / 420)
        colour = [60] if far > .6 else [54] if far > .3 else [24]
        l, r, f, b = x - w / 2, x + w / 2, z - w / 2, z + w / 2
        side = r if x < eye[0] else l
        parts = [([(side, 0, f), (side, 0, b), (side, -h, b), (side, -h, f)], .45), ([(l, 0, f), (r, 0, f), (r, -h, f), (l, -h, f)], .8)]
        if h < 28:
            parts.append(([(l, -h, f), (r, -h, f), (r, -h, b), (l, -h, b)], 1))
        for corners, bright in parts:
            p = face(corners, eye, bright, colour, colour)
            if p:
                p.layer = n
                scene.add(p)
                ground.old.append(p)


def main():
    scene = Scene()
    scene.add(Backdrop(top="black", bottom="midnight blue"), Stars())
    ground = Box(y=125, width=400, height=150, colour="dark grey", flat=True, brightness=.5, layer=-1)
    ground.old = []
    ground.every_frame(fly)
    scene.add(ground)
    scene.play()


main()
