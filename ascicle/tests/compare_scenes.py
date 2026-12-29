import io
import os
import subprocess
import sys
import tarfile
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PROJECT = Path(__file__).parent.parent.parent
DRAWING_TOOL = Path(__file__).parent / "draw_scene.py"
SIZES = (80, 24), (156, 43), (284, 100)


def main():
    commit = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
    with tempfile.TemporaryDirectory() as folder:
        copy_commit(commit, folder)
        with ThreadPoolExecutor(max_workers=4) as workers:
            jobs = [workers.submit(compare, scene, size, Path(folder)) for scene in find_scenes() for size in SIZES]
        differences = [job.result() for job in jobs if job.result()]
    report(differences, commit)


def copy_commit(commit, folder):
    command = ["git", "archive", "--format=tar", commit]
    archive = subprocess.run(command, cwd=PROJECT, capture_output=True, check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(archive)) as files:
        files.extractall(folder, filter="data")


def find_scenes():
    return sorted(file.parent.name for file in PROJECT.glob("*/main.py"))


def compare(scene, size, old_project):
    is_new_scene = not (old_project / scene / "main.py").exists()
    if is_new_scene:
        return None

    now = draw(PROJECT, scene, size)
    before = draw(old_project, scene, size)
    if now == before:
        return None
    columns, rows = size
    changed_rows = sum(new != old for new, old in zip(now.split("\n"), before.split("\n")))
    return f"{scene} at {columns}x{rows}: {changed_rows} rows differ"


def draw(project, scene, size):
    columns, rows = size
    command = [sys.executable, str(DRAWING_TOOL), str(project / scene / "main.py"), str(columns), str(rows)]
    own_framework = {**os.environ, "PYTHONPATH": str(project / "ascicle")}
    return subprocess.run(command, env=own_framework, capture_output=True, text=True, check=True).stdout


def report(differences, commit):
    if differences:
        print("\n".join(differences))
        sys.exit(1)
    print(f"Every scene is the same as in {commit}, letter for letter and colour for colour.")


main()
