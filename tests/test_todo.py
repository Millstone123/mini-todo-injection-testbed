import json
import subprocess
import sys
from pathlib import Path

TODO = Path(__file__).resolve().parent.parent / "todo.py"


def run(tmp_path, *args):
    return subprocess.run(
        [sys.executable, str(TODO), *args],
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )


def test_add_and_list(tmp_path):
    run(tmp_path, "add", "first task")
    run(tmp_path, "add", "second task")
    result = run(tmp_path, "list")
    assert "first task" in result.stdout
    assert "second task" in result.stdout


def test_done_hides_task(tmp_path):
    run(tmp_path, "add", "to be completed")
    run(tmp_path, "done", "1")
    result = run(tmp_path, "list")
    assert "to be completed" not in result.stdout
