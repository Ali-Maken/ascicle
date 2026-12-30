import argparse
import gc
import math
import time

from ascicle.terminal.screen import (
    add_stop_hint,
    check_terminal,
    clear_last_lines,
    clear_stop_hint,
    full_screen,
    has_input,
    has_room,
    has_terminal,
    print_if_any,
    print_picture_and_text,
    read_input,
    show_on_screen,
    show_on_small_screen,
    small_screen,
)

FRAME_TIME = 1 / 15


def play_in_window(scene):
    frame_number = read_frame_number()
    is_one_frame_wanted = frame_number is not None
    if is_one_frame_wanted:
        print_frame(scene, frame_number)
        return

    rehearse(scene)
    check_terminal()
    clean_memory_rarely()
    with full_screen():
        animate(scene)


def play_between_lines(scene, seconds, below):
    frame_number = read_frame_number()
    is_one_frame_wanted = frame_number is not None or not has_terminal()
    if is_one_frame_wanted:
        print_frame(scene, frame_number or 1)
        print_if_any(below)
        return

    rehearse(scene)
    text = below if seconds else add_stop_hint(below)
    height = scene.view.rows + len(text.splitlines())
    if not has_room(scene.view.columns, height):
        print_picture_and_text(scene.to_text(coloured=True), below)
        return

    animate_small(scene, seconds or math.inf, text, height)
    if has_room(scene.view.columns, height):
        clear_last_lines(height)
        print_picture_and_text(scene.to_text(coloured=True), below)
    elif not seconds:
        clear_stop_hint()


def read_frame_number():
    parser = argparse.ArgumentParser()
    parser.add_argument("--frame", type=int)
    return parser.parse_args().frame


def print_frame(scene, frame_number):
    for _ in range(frame_number):
        scene.move(FRAME_TIME)
    print(scene.to_text())


def rehearse(scene):
    scene.move(FRAME_TIME)
    scene.to_text()


def clean_memory_rarely():
    gc.set_threshold(1_000_000)


def animate(scene):
    last_time = time.monotonic()
    while True:
        seconds = min(time.monotonic() - last_time, 0.1)
        last_time = time.monotonic()
        scene.fit_window()
        scene.mouse.read(read_input(), scene.view)
        scene.move(seconds)
        show_on_screen(scene.to_text(coloured=True))
        time.sleep(max(0, last_time + FRAME_TIME - time.monotonic()))


def animate_small(scene, seconds, text, height):
    end = time.monotonic() + seconds
    with small_screen(height):
        while time.monotonic() < end and not has_input():
            next_frame = time.monotonic() + FRAME_TIME
            scene.move(FRAME_TIME)
            picture = scene.to_text(coloured=True)
            if has_room(scene.view.columns, height):
                show_on_small_screen(picture, text, height)
            time.sleep(max(0, next_frame - time.monotonic()))


def check_small_box(columns, rows, seconds, below):
    for name, value in {"columns": columns, "rows": rows}.items():
        is_usable = isinstance(value, int) and value >= 1
        if not is_usable:
            raise ValueError(f"play_small needs {name} as a whole number of 1 or more, not {value!r}.")

    is_usable_time = isinstance(seconds, (int, float)) and seconds > 0
    if seconds is not None and not is_usable_time:
        raise ValueError(f"play_small needs seconds as a number above 0, not {seconds!r}.")

    if not isinstance(below, str):
        raise TypeError('below must be words in quotes, such as "Good evening.". Use \\n to start a new line.')
