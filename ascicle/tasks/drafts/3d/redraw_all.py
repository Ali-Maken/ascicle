"""How slow are today's scenes if every thing must be drawn again each frame, as a moving camera needs?"""
import os, sys, runpy, time
from pathlib import Path
from unittest import mock
from ascicle import Scene
from ascicle.scene import clean_memory_rarely
from ascicle.things.thing import Thing
os.environ["COLUMNS"], os.environ["LINES"] = "363", "100"
f = sys.argv[1]; sys.argv = [f]; sys.path.insert(0, str(Path(f).parent))
def run(scene):
    scene.rehearse(); clean_memory_rarely()
    res = []
    for forget in (False, True):
        s = time.perf_counter()
        for _ in range(20):
            if forget: scene.drawings = {}
            scene.move(1/15); scene.to_text(coloured=True)
        res.append((time.perf_counter() - s) / 20 * 1000)
    print(f"{Path(f).parent.name:14} normal {res[0]:.0f} ms, all drawn again {res[1]:.0f} ms", flush=True)
with mock.patch.object(Scene, "play", run): runpy.run_path(f)
