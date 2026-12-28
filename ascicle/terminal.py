import signal
import sys
import termios
import tty
from contextlib import contextmanager


@contextmanager
def full_screen():
    ignore_ctrl_z()
    treat_kill_like_ctrl_c()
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


def treat_kill_like_ctrl_c():
    signal.signal(signal.SIGTERM, signal.default_int_handler)


def open_screen():
    tty.setcbreak(sys.stdin)
    enter_separate_screen = "\033[?1049h"
    hide_cursor = "\033[?25l"
    print(enter_separate_screen + hide_cursor, end="")


def show_on_screen(text):
    move_cursor_home = "\033[H"
    print(move_cursor_home + text, end="", flush=True)


def close_screen(normal_input):
    reset_colour = "\033[0m"
    show_cursor = "\033[?25h"
    leave_separate_screen = "\033[?1049l"
    print(reset_colour + show_cursor + leave_separate_screen, end="", flush=True)
    termios.tcsetattr(sys.stdin, termios.TCSAFLUSH, normal_input)
