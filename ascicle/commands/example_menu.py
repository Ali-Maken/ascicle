import subprocess
import sys
from contextlib import suppress
from pathlib import Path

from ascicle.commands.colour_chart import paint
from ascicle.terminal.screen import (
    clear_last_lines,
    has_room,
    has_terminal,
    show_on_small_screen,
    small_screen,
    wait_for_keys,
)

EXAMPLES = Path(__file__).parent.parent / "examples"
HINTS = [
    "  Zoom out first (Cmd or Ctrl and -): smaller letters, sharper picture.",
    "",
    "  ↑ ↓ to move, Enter to play, q to leave",
]


def open_example_menu():
    names = find_examples()
    can_show_menu = has_terminal() and has_room(columns=72, rows=count_lines(names))
    if not can_show_menu:
        print("\n".join(names))
        return

    name = choose_example(names, names[0])
    while name:
        play_example(name)
        name = choose_example(names, name)


def find_examples():
    names = [main_file.parent.name for main_file in EXAMPLES.glob("*/main.py")]
    return sorted(names, key=count_lines_of_code)


def count_lines_of_code(name):
    return sum(len(file.read_text().splitlines()) for file in (EXAMPLES / name).glob("*.py"))


def choose_example(names, marked):
    height = count_lines(names)
    choice = None
    with small_screen(height):
        choice = wait_for_choice(names, marked, height)
    clear_last_lines(height)
    return choice


def wait_for_choice(names, marked, height):
    while True:
        show_on_small_screen(write_menu(names, marked), "", height)
        keys = wait_for_keys()
        is_enter = "\n" in keys or "\r" in keys
        if is_enter:
            return marked
        if "q" in keys:
            return None
        position = names.index(marked) + count_steps_down(keys)
        marked = names[position % len(names)]


def count_steps_down(keys):
    arrow_up, arrow_down = "\033[A", "\033[B"
    return keys.count(arrow_down) - keys.count(arrow_up)


def write_menu(names, marked):
    pale_blue = 110
    lines = [paint(f"  > {name}", pale_blue) if name == marked else f"    {name}" for name in names]
    return "\n".join(["", "  Pick an example, from simple to complex:", "", *lines, "", *HINTS, ""])


def count_lines(names):
    return len(write_menu(names, names[0]).splitlines())


def play_example(name):
    main_file = EXAMPLES / name / "main.py"
    if not main_file.exists():
        sys.exit(f'There is no example called "{name}". Choose from {", ".join(find_examples())}.')

    example = subprocess.Popen([sys.executable, main_file])
    while example.poll() is None:
        with suppress(KeyboardInterrupt):
            example.wait()


if __name__ == "__main__":
    open_example_menu()
