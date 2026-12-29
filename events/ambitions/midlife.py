# The same question at 40: keep the ambition, or change it (engine/ambitions.py).

from ._second_thoughts import OLDER_DREAMS

EVENT = {
    "id": "ambition_midlife",
    "min_age": 40,
    "max_age": 64,
    "followup_only": True,
    "title": "Halfway, Give or Take",
    "description": (
        "Forty. A card on the mat says 'over the hill' and has a sheep on it. You sit on the "
        "edge of the bath for a while with the radio off.\n\n"
        "What is the rest of it going to be about? Pick the same thing again and you carry on "
        "from where you'd got to. Pick another, and the life will lean that way instead."
    ),
    "options": OLDER_DREAMS,
}
