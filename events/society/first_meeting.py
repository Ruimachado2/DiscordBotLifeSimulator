# The Order of the Left Spoon: a meeting. The right manners are the life's
# hidden answer, not the dice's. Booked by engine/society.py.

from ._manners import tries

EVENT = {
    "id": "society_first_meeting",
    "title": "Beneath the Launderette",
    "description": "There's a door behind the last washing machine that you've always thought was a cupboard. It's cold, it's midnight and something behind it is breathing to a steady beat.\n\nHat on or off? One knock or two? Which hand for the spoon? They'll tut once for each thing you get wrong. They won't say which.",
    "followup_only": True,
    "once": True,
    "conditions": {"flags": ["society_invited"]},
    "options": tries(last_meeting=False),
}
