"""
Only one balance report at a time on this computer. Two at once share the
same cores, so both crawl.

The lock is one file in the system's temporary folder, so every checkout
and worktree sees it. The operating system holds it for the running
process and lets go when that process ends, however it ends, so a crash
or a closed window never leaves it stuck.
"""

import contextlib
import os
import sys
import tempfile
from collections.abc import Iterator
from datetime import datetime
from pathlib import Path
from typing import IO

LOCK_PATH = Path(tempfile.gettempdir()) / "life_simulator_balance.lock"

# The byte that is locked. It's far past the text, because Windows won't
# let another process read a locked byte.
_LOCKED_BYTE = 1 << 30


class AlreadyRunning(Exception):
    """Another run holds the lock. The message says which one."""


def _try_lock(file: IO[str]) -> bool:
    try:
        if sys.platform == "win32":
            import msvcrt

            file.seek(_LOCKED_BYTE)
            msvcrt.locking(file.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl

            fcntl.flock(file.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return False

    return True


@contextlib.contextmanager
def only_one_run(what: str, path: Path = LOCK_PATH) -> Iterator[None]:
    """
    Hold the lock while the block runs. Raises AlreadyRunning, saying what
    holds it, if another run (in this or any other folder) has it.
    """

    with open(path, "a+", encoding="utf-8") as file:
        if not _try_lock(file):
            file.seek(0)
            raise AlreadyRunning(file.read().strip() or "another run")

        file.seek(0)
        file.truncate()
        file.write(f"{what}, process {os.getpid()}, in {os.getcwd()}, ")
        file.write(f"started {datetime.now():%Y-%m-%d %H:%M}\n")
        file.flush()
        yield
        # Closing the file lets go of the lock.
