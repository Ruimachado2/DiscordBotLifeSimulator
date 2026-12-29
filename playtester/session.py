"""
State shared by the tester's modules during one run. Read and change it
as session.LUCKY, session.VETOED...
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .runlog import RunLog
    from .screen import Screen

# The log of the current interactive session (None when not logging).
SESSION_LOG: "RunLog | None" = None

# Events vetoed today (not drawn again until the day moves on), and
# whether a lucky token is armed for the next roll.
VETOED: list[str] = []
LUCKY = False

# Whether the next roll is a high-stakes poll (the "stakes" command).
STAKES = False

# How many voters simulated runs pretend to have (0 = no poll, just a
# pick, so the voting rules don't apply). Set by --voters.
VOTERS = 0

# --play: show the game as players see it on Discord, with no testing
# details (draw odds, ids, flags) and no testing commands.
PLAY = False

# --play in a big enough terminal: the split screen, with the character
# always in view at the top (None when the text just scrolls).
SCREEN: "Screen | None" = None
