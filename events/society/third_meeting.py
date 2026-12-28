# The Order of the Left Spoon: a meeting. The right manners are the life's
# hidden answer, not the dice's. Booked by engine/society.py.

from ._manners import tries

EVENT = {
    "id": "society_third_meeting",
    "title": "The Last Knock",
    "description": "The door is already going a bit bricky at the edges. You can hear them all behind it, holding their breath and, you think, a cake.\n\nThis is the last time it will be a door. Count the tuts, then choose your manners.",
    "followup_only": True,
    "once": True,
    "conditions": {"flags": ["society_invited"]},
    "options": tries(last_meeting=True),
}
