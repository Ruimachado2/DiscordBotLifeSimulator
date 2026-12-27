# The last time of asking, at 65 (engine/ambitions.py).

from copy import deepcopy

from ._second_thoughts import OLDER_DREAMS

EVENT = {
    "id": "ambition_late",
    "min_age": 65,
    "followup_only": True,
    "title": "What's Left on the List",
    "description": (
        "Your bus pass has arrived. So has a quiet morning with nothing in it, and a list you "
        "wrote so long ago that the ink has gone brown.\n\n"
        "There's time for one more go at something. Pick the same thing again and you carry on "
        "from where you'd got to."
    ),
    "options": deepcopy(OLDER_DREAMS),
}
