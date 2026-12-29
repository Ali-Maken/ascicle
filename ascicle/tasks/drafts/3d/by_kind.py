"""Which kinds of things are slow to draw again? Sky and stars stay put, so they are counted apart."""
import os, sys, runpy, time
from collections import defaultdict
from pathlib import Path
from unittest import mock
from ascicle import Scene
from ascicle.picture.drawing import draw_thing
from ascicle.things.thing import Place, find_visible_things
os.environ["COLUMNS"], os.environ["LINES"] = "363", "100"
f = sys.argv[1]; sys.argv = [f]; sys.path.insert(0, str(Path(f).parent))
def run(scene):
    scene.rehearse(); cost = defaultdict(float); count = defaultdict(int)
    things = find_visible_things(scene.things, Place())
    for _ in range(3):
        for thing, place in things:
            kind = type(thing).__name__ + (" grain" if getattr(thing, "grain", 0) else "") + (" glow" if getattr(thing, "glow", 0) else "") + (" flat" if getattr(thing, "flat", 0) else "")
            s = time.perf_counter(); draw_thing(thing, place, scene.view); cost[kind] += (time.perf_counter() - s) / 3 * 1000; count[kind] += 1
    top = sorted(cost.items(), key=lambda kv: -kv[1])[:5]
    print(f"{Path(f).parent.name:13}", ", ".join(f"{k} x{count[k] // 3}: {v:.0f} ms" for k, v in top), flush=True)
with mock.patch.object(Scene, "play", run): runpy.run_path(f)
