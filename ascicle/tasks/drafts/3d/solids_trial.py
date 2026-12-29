"""Throwaway: turning solids, each face one flat polygon with its own light. Whole things sorted far to near."""
import math
from ascicle import Backdrop, Ball, Box, Polygon, Scene, Stars
LENS = 110
def norm(a, b, c):
    u = [b[i] - a[i] for i in range(3)]; v = [c[i] - a[i] for i in range(3)]
    n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]); k = math.hypot(*n) or 1
    return [q / k for q in n]
def box(w, h, d):
    x, y, z = w/2, h/2, d/2
    p = [(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]
    return [[p[i] for i in f] for f in ((0,1,2,3),(5,4,7,6),(4,0,3,7),(1,5,6,2),(4,5,1,0),(3,2,6,7))]
def round_solid(r_top, r_bottom, h, n=14):
    ring = lambda r, y: [(r*math.cos(2*math.pi*i/n), y, r*math.sin(2*math.pi*i/n)) for i in range(n)]
    t, b = ring(r_top, -h/2), ring(r_bottom, h/2)
    sides = [[t[i], t[(i+1)%n], b[(i+1)%n], b[i]] for i in range(n)]
    return sides + [t[::-1], b]
THINGS = [(-52, 0, 0, box(34, 34, 34), "orange"), (0, 0, 0, round_solid(13, 13, 40), "teal"), (52, 0, 0, round_solid(.5, 20, 40), "purple")]
def spin(stage, scene):
    for p in stage.old: scene.remove(p)
    stage.old = []
    a = scene.time * .5; tilt = .35
    for ox, oy, oz, faces, colour in THINGS:
        for face in faces:
            pts = []
            for x, y, z in face:
                x, z = x*math.cos(a) - z*math.sin(a), x*math.sin(a) + z*math.cos(a)
                x, y, z = x+ox, y+oy, z+oz
                y, z = y*math.cos(tilt) - z*math.sin(tilt), y*math.sin(tilt) + z*math.cos(tilt)
                pts.append((x, y, z + 150))
            n = norm(*pts[:3])
            mid = [sum(q[i] for q in pts)/len(pts) for i in range(3)]
            if sum(n[i]*mid[i] for i in range(3)) >= 0:
                n = [-q for q in n]
                if colour == "x": continue
            else:
                pass
            facing = sum(norm(*pts[:3])[i]*mid[i] for i in range(3)) < 0
            if colour == "orange" and not facing: continue
            if colour != "orange" and facing: continue
            light = max(.15, .3 + .4*-n[0]*.8 + .5*-n[1] + .45*-n[2])
            flat = [(x*LENS/z, y*LENS/z) for x, y, z in pts]
            cx = sum(q[0] for q in flat)/len(flat); cy = sum(q[1] for q in flat)/len(flat)
            p = Polygon([(x-cx, y-cy) for x, y in flat], x=cx, y=cy+48, flat=True, colour=colour, brightness=min(1, light))
            scene.add(p); stage.old.append(p)
def main():
    scene = Scene(); scene.add(Backdrop(top="black", bottom="midnight blue"), Stars())
    stage = Box(y=200, width=1, height=1); stage.old = []; stage.every_frame(spin); scene.add(stage); scene.play()
main()
