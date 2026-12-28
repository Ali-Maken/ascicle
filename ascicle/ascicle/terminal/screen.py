import os
import select
import signal
import sys
import termios
import tty
from contextlib import contextmanager


def check_terminal():
    has_terminal = sys.stdin.isatty() and sys.stdout.isatty()
    if not has_terminal:
        raise RuntimeError("Playing needs a terminal window. To print one frame instead, add --frame 30.")


@contextmanager
def full_screen():
    ignore_ctrl_z()
    stop_cleanly_when_killed()
    normal_input = termios.tcgetattr(sys.stdin)
    try:
        open_screen()
        yield
    except KeyboardInterrupt:
        pass
    finally:
        close_screen(normal_input)


def ignore_ctrl_z():
    signal.signal(signal.SIGTSTP, signal.SIG_IGN)


def stop_cleanly_when_killed():
    signal.signal(signal.SIGINT, signal.default_int_handler)
    signal.signal(signal.SIGTERM, signal.default_int_handler)
    signal.signal(signal.SIGQUIT, signal.default_int_handler)


def open_screen():
    tty.setcbreak(sys.stdin)
    enter_separate_screen = "\033[?1049h"
    hide_cursor = "\033[?25l"
    report_mouse = "\033[?1003h\033[?1006h"
    print(enter_separate_screen + hide_cursor + report_mouse, end="")


def read_input():
    has_input = select.select([sys.stdin], [], [], 0)[0]
    if not has_input:
        return ""
    return os.read(sys.stdin.fileno(), 4096).decode(errors="ignore")


def show_on_screen(text):
    move_cursor_home = "\033[H"
    print(move_cursor_home + text, end="", flush=True)


def close_screen(normal_input):
    ignore_mouse = "\033[?1003l\033[?1006l"
    reset_colour = "\033[0m"
    show_cursor = "\033[?25h"
    leave_separate_screen = "\033[?1049l"
    print(ignore_mouse + reset_colour + show_cursor + leave_separate_screen, end="", flush=True)
    termios.tcsetattr(sys.stdin, termios.TCSAFLUSH, normal_input)
