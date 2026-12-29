"""Throwaway: a night city with windows on front and side walls. MODE=sort draws far to near by centre, MODE=depth remembers a depth per letter."""
import math, os, random
import ascicle.scene as engine
from ascicle import Backdrop, Box, Scene, Stars
from ascicle.picture.point import Point, PARTS
MODE = os.environ.get("MODE", "depth")
LENS = 100
random.seed(7)
real_stack = engine.stack_drawings
STATE = {"faces": [], "points": 0}


def make_city():
    faces = []
    for z in range(30, 430, 26):
        for side in (-1, 1):
            x, w, h = side * random.uniform(30, 48) + side * random.choice([0, 0, 45, 90]), random.uniform(20, 28), random.uniform(35, 120)
            colour = random.choice([(17,), (54,), (24,), (53,)])
            l, r, f, b = x - w/2, x + w/2, z - w/2, z + w/2
            s = r if side < 0 else l
            out = .15 * -side
            faces.append((((l, 0, f), (r, 0, f), (r, -h, f), (l, -h, f)), .7, colour))
            faces.append((((s, 0, f), (s, 0, b), (s, -h, b), (s, -h, f)), .4, colour))
            glow = random.choice([(222,), (229,), (215,)])
            for wy in range(6, int(h) - 4, 9):
                for k in range(3):
                    if random.random() < .45:
                        a = l + w * (k + .3) / 3
                        faces.append((((a, -wy, f - .15), (a + 3, -wy, f - .15), (a + 3, -wy - 4, f - .15), (a, -wy - 4, f - .15)), 1, glow))
                    if random.random() < .45:
                        a = f + w * (k + .3) / 3
                        faces.append((((s + out, -wy, a), (s + out, -wy, a + 3), (s + out, -wy - 4, a + 3), (s + out, -wy - 4, a)), .9, glow))
    return faces


CITY = make_city()


def see(p, eye):
    dx, dz = p[0] - eye[0], p[2] - eye[2]
    c, s = eye[3]
    return dx * c - dz * s, p[1] - eye[1], max(4, dx * s + dz * c)


def spans(corners, view):
    """rows with left and right column, and 1/distance at both ends"""
    k, wide = view.rows_per_unit, view.rows_per_unit * view.letter_shape
    pts = [(view.columns / 2 + x * LENS / z * wide, view.rows / 2 + y * LENS / z * k, 1 / z) for x, y, z in corners]
    top, bottom = max(0, math.ceil(min(p[1] for p in pts) - .5)), min(view.rows, math.ceil(max(p[1] for p in pts) - .5))
    for row in range(top, bottom):
        line, cuts = row + .5, []
        for (x1, y1, q1), (x2, y2, q2) in zip(pts, pts[1:] + pts[:1]):
            if (y1 > line) != (y2 > line):
                t = (line - y1) / (y2 - y1); cuts.append((x1 + (x2 - x1) * t, q1 + (q2 - q1) * t))
        if len(cuts) == 2:
            (l, ql), (r, qr) = sorted(cuts)
            first, last = max(0, math.ceil(l - .5)), min(view.columns, math.ceil(r - .5))
            if first < last:
                step = (qr - ql) / (r - l)
                yield row, first, last, ql + (first + .5 - l) * step, step


def stack(drawings, view):
    picture = real_stack(drawings, view)
    t = STATE["time"]
    turn = .10 * math.sin(t / 3)
    eye = (6 * math.sin(t / 4), -24, t * 10 % 26, (math.cos(turn), math.sin(turn)))
    seen = []
    for corners, light, colour in CITY:
        pts = [see(c, eye) for c in corners]
        if all(p[2] <= 4 for p in pts): continue
        far = sum(p[2] for p in pts) / 4
        seen.append((far, pts, light * max(.35, 1 - far / 520), colour))
    seen.sort(key=lambda f: -f[0])
    size = view.rows * view.columns
    depth, owner, count = [0.0] * size, [None] * size, 0
    for far, pts, light, colour in seen:
        point = Point(round(light, 2), colour)
        for row, first, last, q, step in spans(pts, view):
            base = row * view.columns; count += last - first
            if MODE == "sort":
                owner[base + first:base + last] = [point] * (last - first)
            else:
                for spot in range(base + first, base + last):
                    if q > depth[spot]:
                        depth[spot] = q; owner[spot] = point
                    q += step
    STATE["points"] = count
    for spot, point in enumerate(owner):
        if point:
            row, column = divmod(spot, view.columns)
            for part in PARTS: picture[row, column, part] = point
    return picture


def tick(ground, scene): STATE["time"] = scene.time


engine.stack_drawings = stack
scene = Scene()
scene.add(Backdrop(top="black", middle="midnight blue", bottom="black"), Stars(count=60))
road = Box(y=125, width=400, height=150, colour="dark grey", flat=True, brightness=.45, layer=-1)
road.every_frame(tick); scene.add(road); STATE["time"] = 0
scene.play()
print(MODE, "faces", len(CITY), "letters filled", STATE["points"])
