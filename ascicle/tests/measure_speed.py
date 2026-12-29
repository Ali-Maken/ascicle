import os
import runpy
import subprocess
import sys
import time
from pathlib import Path
from unittest import mock

from ascicle import Scene
from ascicle.scene import clean_memory_rarely

SCENES = sorted(Path(__file__).parent.parent.parent.glob("*/main.py"))


def main():
    wanted_scenes = sys.argv[1:]
    if wanted_scenes:
        measure(wanted_scenes[0])
        return

    for scene in SCENES:
        measure_in_a_fresh_start(scene)


def measure_in_a_fresh_start(scene):
    subprocess.run([sys.executable, "-m", "tests.measure_speed", str(scene)], check=True)


def measure(scene_file):
    os.environ["COLUMNS"], os.environ["LINES"] = "363", "100"
    sys.argv = [scene_file]
    sys.path.insert(0, str(Path(scene_file).parent))
    with mock.patch.object(Scene, "play", print_average_frame_time):
        runpy.run_path(scene_file)


def print_average_frame_time(scene):
    scene.rehearse()
    clean_memory_rarely()
    frames = 30
    start = time.perf_counter()
    for _ in range(frames):
        scene.move(1 / 15)
        scene.to_text(coloured=True)
    milliseconds = (time.perf_counter() - start) / frames * 1000
    name = Path(sys.argv[0]).parent.name
    print(f"{name}: {milliseconds:.0f} ms per frame at 363x100")


main()
