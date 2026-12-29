"""
Reading the keyboard one key at a time, on Windows and on Linux or macOS,
for the split screen (screen.py).
"""

import contextlib
import os
import sys
import time
from collections.abc import Iterator

# What read_key() returns for the keys that aren't characters.
ENTER = "enter"
BACKSPACE = "backspace"
ESCAPE = "escape"
UP = "up"
DOWN = "down"
LEFT = "left"
RIGHT = "right"
PAGE_UP = "page up"
PAGE_DOWN = "page down"
UNKNOWN = "unknown"

# How long read_key() waits before giving up, so the caller can check
# whether the window was resized.
WAIT_SECONDS = 0.1

CONTROL_KEYS = {
    "\r": ENTER,
    "\n": ENTER,
    "\b": BACKSPACE,
    "\x7f": BACKSPACE,
    "\x1b": ESCAPE,
}


def plain_key(character: str) -> str:
    """A character as read from the keyboard, or the name of the key it stands for."""

    if character == "\x03":
        raise KeyboardInterrupt
    if character in ("\x04", "\x1a"):  # Ctrl+D, Ctrl+Z
        raise EOFError

    return CONTROL_KEYS.get(character, character)


if sys.platform == "win32":
    import msvcrt

    # Special keys arrive as one of these marks, then a letter.
    SPECIAL_MARKS = ("\x00", "\xe0")
    SPECIAL_KEYS = {
        "H": UP,
        "P": DOWN,
        "K": LEFT,
        "M": RIGHT,
        "I": PAGE_UP,
        "Q": PAGE_DOWN,
    }

    @contextlib.contextmanager
    def raw_keys() -> Iterator[None]:
        """Nothing to set up on Windows."""

        yield

    def read_key() -> str | None:
        """The next key, or None if nothing is pressed for a moment."""

        give_up_at = time.monotonic() + WAIT_SECONDS

        while not msvcrt.kbhit():
            if time.monotonic() > give_up_at:
                return None
            time.sleep(0.01)

        character = msvcrt.getwch()

        # The letter is always ready, but kbhit() doesn't see it. (An "à" typed
        # as text looks the same as the mark: no command needs one.)
        if character in SPECIAL_MARKS:
            return SPECIAL_KEYS.get(msvcrt.getwch(), UNKNOWN)

        return plain_key(character)

else:
    import codecs
    import select
    import termios
    import tty

    # Special keys arrive as Escape and then one of these.
    SPECIAL_KEYS = {
        "[A": UP,
        "[B": DOWN,
        "[D": LEFT,
        "[C": RIGHT,
        "OA": UP,
        "OB": DOWN,
        "OD": LEFT,
        "OC": RIGHT,
        "[5~": PAGE_UP,
        "[6~": PAGE_DOWN,
    }

    @contextlib.contextmanager
    def raw_keys() -> Iterator[None]:
        """Get each key as it's pressed, without the terminal showing it too."""

        keyboard = sys.stdin.fileno()
        before = termios.tcgetattr(keyboard)
        tty.setcbreak(keyboard)

        try:
            yield
        finally:
            termios.tcsetattr(keyboard, termios.TCSADRAIN, before)

    def _waiting(seconds: float) -> bool:
        return bool(select.select([sys.stdin.fileno()], [], [], seconds)[0])

    def _read_character() -> str:
        """One character, which can be several bytes long."""

        decoder = codecs.getincrementaldecoder("utf-8")(errors="replace")

        while True:
            byte = os.read(sys.stdin.fileno(), 1)
            if not byte:
                raise EOFError
            character = decoder.decode(byte)
            if character:
                return character

    def read_key() -> str | None:
        """The next key, or None if nothing is pressed for a moment."""

        if not _waiting(WAIT_SECONDS):
            return None

        character = _read_character()

        if character != "\x1b" or not _waiting(0.02):
            return plain_key(character)

        code = _read_character()

        # A code ends with a letter or "~" (the "[" or "O" it starts with doesn't count).
        while len(code) < 8 and (len(code) == 1 or not (code[-1].isalpha() or code[-1] == "~")):
            if not _waiting(0.02):
                break
            code += _read_character()

        return SPECIAL_KEYS.get(code, UNKNOWN)
