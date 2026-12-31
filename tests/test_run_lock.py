"""Only one balance report at a time (playtester/run_lock.py)."""

import subprocess
import sys
import time
from pathlib import Path

import pytest

from playtester.run_lock import AlreadyRunning, only_one_run

PROJECT = Path(__file__).resolve().parent.parent


def test_a_second_run_is_refused_and_told_what_holds_it(tmp_path: Path) -> None:
    lock = tmp_path / "balance.lock"

    with (
        only_one_run("the first run", lock),
        pytest.raises(AlreadyRunning, match="the first run"),
        only_one_run("the second run", lock),
    ):
        pass


def test_the_next_run_can_start_when_one_ends(tmp_path: Path) -> None:
    lock = tmp_path / "balance.lock"

    with only_one_run("the first run", lock):
        pass

    with only_one_run("the second run", lock):
        pass


def test_a_killed_run_does_not_leave_the_lock_stuck(tmp_path: Path) -> None:
    lock = tmp_path / "balance.lock"
    holder = subprocess.Popen(
        [
            sys.executable,
            "-c",
            "import sys, time; from pathlib import Path\n"
            "from playtester.run_lock import only_one_run\n"
            "with only_one_run('another process', Path(sys.argv[1])):\n"
            "    print('locked', flush=True); time.sleep(60)",
            str(lock),
        ],
        cwd=PROJECT,
        stdout=subprocess.PIPE,
        text=True,
    )

    try:
        assert holder.stdout is not None
        assert holder.stdout.readline().strip() == "locked"

        with pytest.raises(AlreadyRunning, match="another process"), only_one_run("mine", lock):
            pass
    finally:
        holder.kill()
        holder.wait()

    # Windows can take a moment to let go of a killed process's lock.
    for _ in range(100):
        try:
            with only_one_run("mine", lock):
                return
        except AlreadyRunning:
            time.sleep(0.1)

    pytest.fail("the lock stayed held after its run was killed")
