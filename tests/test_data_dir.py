"""~/.freefall holds the brain's control socket, so it must stay private (0700)."""

import os
import stat

import pytest

from freefall.server import socket_path
from freefall.tasks import TaskStore


def mode(path):
    return stat.S_IMODE(path.stat().st_mode)


@pytest.fixture
def home(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))
    return tmp_path


def test_task_store_creates_a_private_data_dir(home):
    TaskStore(home / ".freefall" / "tasks.sqlite").close()
    assert mode(home / ".freefall") == 0o700


def test_umask_does_not_weaken_the_data_dir(home):
    old = os.umask(0o777)
    try:
        TaskStore(home / ".freefall" / "tasks.sqlite").close()
    finally:
        os.umask(old)
    assert mode(home / ".freefall") == 0o700


def test_umask_does_not_weaken_the_brain_dir(home):
    old = os.umask(0o777)
    try:
        socket_path(8765)
    finally:
        os.umask(old)
    assert mode(home / ".freefall") == 0o700


def test_existing_data_dir_keeps_its_mode(home):
    directory = home / ".freefall"
    directory.mkdir()
    directory.chmod(0o750)
    TaskStore(directory / "tasks.sqlite").close()
    assert mode(directory) == 0o750


def test_first_cli_run_leaves_the_brain_dir_usable(home):
    TaskStore(home / ".freefall" / "tasks.sqlite").close()
    assert socket_path(8765) == home / ".freefall" / "control-8765.sock"


def test_brain_still_refuses_an_insecure_dir_without_chmod(home):
    directory = home / ".freefall"
    directory.mkdir()
    directory.chmod(0o755)
    with pytest.raises(PermissionError):
        socket_path(8765)
    assert mode(directory) == 0o755
