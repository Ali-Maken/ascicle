import argparse
import html
import re
import runpy
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from unittest import mock

from ascicle import Scene
from ascicle.scene import clean_memory_rarely
from tests.helpers import read_colour

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def main():
    wishes = read_wishes()
    sys.argv = [wishes.scene]
    sys.path.insert(0, str(Path(wishes.scene).resolve().parent))
    letter_shape = wishes.letter_height / wishes.letter_width
    window = mock.patch("ascicle.scene.measure_window", return_value=(wishes.columns, wishes.rows, letter_shape))
    with window, mock.patch.object(Scene, "play", lambda scene: photograph(scene, wishes)):
        runpy.run_path(wishes.scene, run_name="__main__")


def read_wishes():
    parser = argparse.ArgumentParser(description="Save a picture of a scene as the user's terminal shows it.")
    parser.add_argument("scene")
    parser.add_argument("picture")
    parser.add_argument("--columns", type=int, default=156)
    parser.add_argument("--rows", type=int, default=43)
    parser.add_argument("--frames", type=int, default=30)
    parser.add_argument("--letter-width", type=float, default=7.62)
    parser.add_argument("--letter-height", type=float, default=16.5)
    parser.add_argument("--mouse", type=float, nargs=2, metavar=("X", "Y"))
    return parser.parse_args()


def photograph(scene, wishes):
    clean_memory_rarely()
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
    size = f"--window-size={int(wishes.columns * wishes.letter_width)},{int(wishes.rows * wishes.letter_height)}"
    with tempfile.TemporaryDirectory() as folder:
        page = Path(folder) / "scene.html"
        page.write_text(make_page(text, wishes))
        picture = f"--screenshot={Path(wishes.picture).resolve()}"
        options = ["--headless", "--disable-gpu", "--force-device-scale-factor=2", "--hide-scrollbars"]
        own_profile = f"--user-data-dir={folder}/chrome"
        subprocess.run([CHROME, *options, own_profile, size, picture, page.as_uri()], capture_output=True, check=True)


def make_page(text, wishes):
    height = wishes.letter_height
    font_size = wishes.letter_width * 1.66
    style = f"""
        body {{ margin: 0; background: #16181b }}
        div {{ display: flex; height: {height}px; white-space: pre }}
        div {{ font: 500 {font_size}px/{height}px "JetBrains Mono", Menlo }}
        b {{ height: {height}px; font-weight: 500 }}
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
