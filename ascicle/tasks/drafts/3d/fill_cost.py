"""Cost per screen point: today's flat fill, a depth buffer, and an exact lit ball."""
import time, math
from ascicle.picture.view import View
from ascicle.picture.point import Point
from ascicle.things.shapes import Polygon, Ball
from ascicle.things.thing import Place
from ascicle.picture.drawing import draw_shape
v = View(363, 100, 2)
def clock(name, f, n=10):
    out = f(); s = time.perf_counter()
    for _ in range(n): f()
    ms = (time.perf_counter() - s) / n * 1000
    print(f"{name:34} {len(out):7} points {ms:7.1f} ms  {ms / len(out) * 1e6:6.0f} ns each")
square = Polygon([(-80, -45), (80, -45), (75, 45), (-78, 45)], flat=True)
place = Place(0, 50)
clock("flat polygon, as today", lambda: draw_shape(square, place, v))
clock("shaded ball, as today", lambda: draw_shape(Ball(width=95, height=95), place, v))
def with_depth():
    depth, pic, p = {}, {}, Point(1, (60,))
    for i, spot in enumerate(draw_shape(square, place, v)):
        d = 100 + i * 1e-5
        if d < depth.get(spot, 1e9):
            depth[spot] = d; pic[spot] = p
    return pic
clock("flat polygon + depth per point", with_depth)
def with_depth_cells():
    p = Point(1, (60,)); size = 363 * 100; depth = [1e9] * size; pic = {}
    for row in range(5, 95):
        base = row * 363; d = 100 + row * .1
        for c in range(60, 300):
            d += .01
            if d < depth[base + c]:
                depth[base + c] = d; pic[base + c] = p
    return pic
clock("depth buffer, one per letter", with_depth_cells)
