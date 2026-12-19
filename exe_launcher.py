"""
Starts the game inside the packaged Windows exe (see build_exe/build.ps1).

With no options it plays by hand, like on Discord, and the character is
saved in a data/ folder beside the exe. Any option of playtest.py still
works, e.g. LifeSimulator.exe --new
"""

import os
import sys
from pathlib import Path

# The database path is relative, so this must happen before anything is imported.
if getattr(sys, "frozen", False):
    os.chdir(Path(sys.executable).resolve().parent)

    # Shows emojis and arrows in the Windows console instead of "?".
    if os.name == "nt":
        import ctypes

        ctypes.windll.kernel32.SetConsoleOutputCP(65001)
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # type: ignore[union-attr]

import contextlib

from playtester.cli import main


def run() -> None:
    if len(sys.argv) == 1:
        sys.argv += ["--play", "--no-log"]
    elif "--help" not in sys.argv and "-h" not in sys.argv:
        sys.argv += ["--no-log"] if "--no-log" not in sys.argv else []

    try:
        main()
    except SystemExit:
        pass
    finally:
        # Keeps the window open after a double-click.
        if getattr(sys, "frozen", False) and sys.stdin and sys.stdin.isatty():
            with contextlib.suppress(EOFError):
                input("\nPress Enter to close...")


if __name__ == "__main__":
    run()
