# The Order of the Left Spoon: a meeting. The right manners are the life's
# hidden answer, not the dice's. Booked by engine/society.py.

from ._manners import tries

EVENT = {
    "id": "society_second_meeting",
    "title": "Beneath the Launderette, Again",
    "description": "The door's still there. It looks as if it had hoped you would be too. Someone has put down a mat that says WELL?\n\nThink about the tuts you've heard, and which choices they show were wrong.",
    "followup_only": True,
    "once": True,
    "conditions": {"flags": ["society_invited"]},
    "options": tries(last_meeting=False),
}
