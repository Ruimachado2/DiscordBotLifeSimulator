# The town mystery, part six: one last go, when the first evening didn't
# settle it. However it ends, the case is closed. Booked by engine/mystery.py.

from ._accuse import accusations

EVENT = {
    "id": "mystery_second_accusation",
    "title": "{case}: One Last Go",
    "description": (
        "The first evening didn't settle it. The town has agreed to come back to the church "
        "hall, once, and this time there's no cake.\n\n"
        "'They want it closed by tonight,' says Inspector Dimmock. 'Then they want the hall "
        "back.' The six suspects are in the same chairs. The case file says who has been "
        "cleared.\n\n"
        "Say who it was, or let it go."
    ),
    "followup_only": True,
    "once": True,
    "conditions": {"flags": ["mystery_open"]},
    "options": [
        *accusations(last_chance=True),
        {
            "label": "Leave it to the police",
            "description": "Let it go. The case will never be solved.",
            "critical_success": "The inspector shakes your hand and says he's learned a lot. He files the case under 'weather', and you sleep like a stone.",
            "success": "The inspector closes the file and puts his cup on it. You feel lighter already.",
            "mild_success": "People grumble, but they do like getting home early.",
            "mild_failure": "The inspector thanks you, bravely. You can hear him being puzzled all the way down the road.",
            "failure": "The town goes home in silence. Six suspects nod to you on the way out, and one of them winks.",
            "critical_failure": "Somebody asks what it was all for. Nobody knows. You're still thinking about it at four in the morning.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "choice_sets": {"flags": ["mystery_unsolved", "-mystery_open"]},
        },
    ],
}
