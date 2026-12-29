import argparse
import html
import os
import re
import runpy
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from unittest import mock

from ascicle import Scene
from tests.helpers import read_colour

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def main():
    wishes = read_wishes()
    os.environ["COLUMNS"], os.environ["LINES"] = str(wishes.columns), str(wishes.rows)
    sys.argv = [wishes.scene]
    sys.path.insert(0, str(Path(wishes.scene).resolve().parent))
    with mock.patch.object(Scene, "play", lambda scene: photograph(scene, wishes)):
        runpy.run_path(wishes.scene)


def read_wishes():
    parser = argparse.ArgumentParser(description="Save a picture of a scene as the user's terminal shows it.")
    parser.add_argument("scene")
    parser.add_argument("picture")
    parser.add_argument("--columns", type=int, default=156)
    parser.add_argument("--rows", type=int, default=43)
    parser.add_argument("--frames", type=int, default=30)
    parser.add_argument("--mouse", type=float, nargs=2, metavar=("X", "Y"))
    return parser.parse_args()


def photograph(scene, wishes):
    start = time.perf_counter()
    for frame in range(wishes.frames):
        is_time_for_the_mouse = wishes.mouse and frame == wishes.frames // 2
        if is_time_for_the_mouse:
            scene.mouse.follow([tuple(wishes.mouse)])
        scene.move(1 / 15)
        text = scene.to_text(coloured=True)
    milliseconds = (time.perf_counter() - start) / wishes.frames * 1000
    print(f"{milliseconds:.0f} ms per frame")
    save_picture(text, wishes)


def save_picture(text, wishes):
    size = f"--window-size={int(wishes.columns * 7.62)},{int(wishes.rows * 16.5)}"
    with tempfile.TemporaryDirectory() as folder:
        page = Path(folder) / "scene.html"
        page.write_text(make_page(text))
        picture = f"--screenshot={Path(wishes.picture).resolve()}"
        options = ["--headless", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={folder}/chrome"]
        subprocess.run([CHROME, *options, size, picture, page.as_uri()], capture_output=True, check=True)


def make_page(text):
    style = """
        body { margin: 0; background: #16181b }
        div { display: flex; height: 16.5px; white-space: pre; font: 500 12.65px/16.5px "JetBrains Mono", Menlo }
        b { height: 16.5px; font-weight: 500 }
    """
    lines = []
    letter_colour = colour_behind = "black"
    for line in text.split("\n"):
        pieces = ""
        for layer, code, letters in re.findall(r"\033\[(38|48);([\d;]+)m|([^\033]+)", line):
            if layer == "38":
                letter_colour = to_web_colour(code)
            elif layer == "48":
                colour_behind = to_web_colour(code)
            else:
                pieces += f'<b style="color:{letter_colour};background:{colour_behind}">{html.escape(letters)}</b>'
        lines.append(f"<div>{pieces}</div>")
    return f"<meta charset='utf-8'><style>{style}</style>{''.join(lines)}"


def to_web_colour(code):
    red, green, blue = (round(strength * 255) for strength in read_colour(code))
    return f"rgb({red},{green},{blue})"


main()
