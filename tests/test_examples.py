import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PROJECT = Path(__file__).parent.parent


class ExamplesTest(unittest.TestCase):
    def test_every_example_runs_as_a_file_from_any_folder(self):
        environment = os.environ | {"PYTHONPATH": str(PROJECT)}
        for name in ("street.py", "coffee/coffee.py"):
            with self.subTest(example=name), tempfile.TemporaryDirectory() as elsewhere:
                command = [sys.executable, str(PROJECT / "examples" / name), "--frame", "3"]
                result = subprocess.run(command, cwd=elsewhere, env=environment, capture_output=True, text=True)
                self.assertEqual(result.stderr, "")
                self.assertNotEqual(result.stdout.strip(), "")
