import fcntl
import os
import pty
import select
import signal
import struct
import subprocess
import sys
import termios
import time
import unittest

PLAY_BALL = """
from ascicle import Ball, Scene

scene = Scene()
scene.add(Ball(y=50, width=60, height=60))
scene.play()
"""

SHOW_MOUSE_AFTERWARDS = """
from ascicle import Scene

scene = Scene()
scene.play()
print("mouse was right of the middle:", scene.mouse.x > 0)
"""

SHOW_SIZE_AFTERWARDS = """
from ascicle import Scene

scene = Scene()
scene.play()
print("size:", scene.view.columns, scene.view.rows)
"""

BREAK_WHILE_PLAYING = """
from ascicle import Ball, Scene

def break_later(ball, scene):
    if scene.time > 0.3:
        raise ValueError("my mistake")

scene = Scene()
ball = Ball(y=50)
ball.every_frame(break_later)
scene.add(ball)
scene.play()
"""


def play_in_terminal(code, stop_signal=None, mouse_signals=b""):
    controller, terminal = pty.openpty()
    settings_before = termios.tcgetattr(terminal)
    process = subprocess.Popen([sys.executable, "-c", code], stdin=terminal, stdout=terminal, stderr=terminal)
    output = read_until_the_scene_opens(controller)
    output += read_for(controller, seconds=0.5)
    os.write(controller, mouse_signals)
    output += read_for(controller, seconds=0.3)
    if stop_signal:
        process.send_signal(stop_signal)
    output += read_for(controller, seconds=0.5)
    process.wait(timeout=10)
    settings_after = termios.tcgetattr(terminal)
    os.close(controller)
    os.close(terminal)
    return output, settings_before == settings_after


def read_until_the_scene_opens(controller):
    output = ""
    latest = time.monotonic() + 10
    while "\033[?1049h" not in output and time.monotonic() < latest:
        output += read_for(controller, seconds=0.05)
    return output


def read_for(controller, seconds):
    output = b""
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        has_output = select.select([controller], [], [], 0.05)[0]
        if has_output:
            output += os.read(controller, 65536)
    return output.decode(errors="ignore")


class TerminalTest(unittest.TestCase):
    def assert_terminal_is_restored(self, output, are_settings_restored):
        self.assertIn("\033[?1049h", output)
        end = output[output.rindex("\033[?1049h") :]
        self.assertIn("\033[0m", end)
        self.assertIn("\033[?25h", end)
        self.assertIn("\033[?1049l", end)
        self.assertIn("\033[?1003l", end)
        self.assertTrue(are_settings_restored)

    def test_ctrl_c_restores_the_terminal(self):
        output, are_settings_restored = play_in_terminal(PLAY_BALL, signal.SIGINT)
        self.assert_terminal_is_restored(output, are_settings_restored)
        self.assertNotIn("Traceback", output)

    def test_ctrl_c_works_even_if_the_starting_program_ignores_it(self):
        usual_reaction = signal.signal(signal.SIGINT, signal.SIG_IGN)
        try:
            output, are_settings_restored = play_in_terminal(PLAY_BALL, signal.SIGINT)
        finally:
            signal.signal(signal.SIGINT, usual_reaction)
        self.assert_terminal_is_restored(output, are_settings_restored)

    def test_kill_restores_the_terminal(self):
        output, are_settings_restored = play_in_terminal(PLAY_BALL, signal.SIGTERM)
        self.assert_terminal_is_restored(output, are_settings_restored)

    def test_ctrl_backslash_restores_the_terminal(self):
        output, are_settings_restored = play_in_terminal(PLAY_BALL, signal.SIGQUIT)
        self.assert_terminal_is_restored(output, are_settings_restored)

    def test_error_restores_the_terminal_and_is_shown_afterwards(self):
        output, are_settings_restored = play_in_terminal(BREAK_WHILE_PLAYING)
        self.assert_terminal_is_restored(output, are_settings_restored)
        self.assertGreater(output.index("my mistake"), output.index("\033[?1049l"))

    def test_picture_is_redrawn_many_times(self):
        output, _ = play_in_terminal(PLAY_BALL, signal.SIGINT)
        self.assertGreater(output.count("\033[H"), 8)

    def test_mouse_signals_reach_the_scene(self):
        output, _ = play_in_terminal(SHOW_MOUSE_AFTERWARDS, signal.SIGINT, mouse_signals=b"\033[<35;70;5M")
        self.assertIn("mouse was right of the middle: True", output)

    def test_picture_fits_when_the_window_changes_while_playing(self):
        controller, terminal = pty.openpty()
        set_window_size(terminal, columns=80, rows=24)
        environment = {name: value for name, value in os.environ.items() if name not in ("COLUMNS", "LINES")}
        command = [sys.executable, "-c", SHOW_SIZE_AFTERWARDS]
        process = subprocess.Popen(command, stdin=terminal, stdout=terminal, stderr=terminal, env=environment)
        read_until_the_scene_opens(controller)
        set_window_size(terminal, columns=120, rows=40)
        read_for(controller, seconds=0.5)
        process.send_signal(signal.SIGINT)
        output = read_for(controller, seconds=0.5)
        process.wait(timeout=10)
        os.close(controller)
        os.close(terminal)
        self.assertIn("size: 120 40", output)


def set_window_size(terminal, columns, rows):
    fcntl.ioctl(terminal, termios.TIOCSWINSZ, struct.pack("HHHH", rows, columns, 0, 0))
