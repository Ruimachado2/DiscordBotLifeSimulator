# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_wedding_gift_list [money_madness/wedding_gift_list.py]: buy_the_goat on a win (in 5 to 12 days)
# --- End of story links ---

# The goat bought off the wedding list comes to stay during the honeymoon.

EVENT = {
    "id": "money_goat_sitting",
    "stages": ["young_adult", "adult"],
    "title": "Honeymoon Goat",
    "description": "The newly married couple are away on honeymoon, and there is a goat on your doorstep with an overnight bag. It is THE goat. The one you bought them.\n\n'You chose him,' says the note, 'so you know what he's like.' You do not.",
    "after": {
        "event": "money_wedding_gift_list",
        "option": "buy_the_goat",
        "outcome": "win",
        "in_days": [5, 12],
    },
    "once": True,
    "options": [
        {
            "label": "Follow the instructions exactly",
            "key": "follow_the_care_note_exactly",
            "description": "All nine pages.",
            "critical_success": "The couple come home to a calm, glossy goat and pay you handsomely. He cries when he leaves.",
            "success": "Page six was the important one. The goat goes home happy and you get a stick of rock.",
            "mild_success": "You both survive. He only eats page nine.",
            "mild_failure": "You mix up his breakfast and his bedtime. He is up all night, and so are you.",
            "failure": "He eats the care note first thing and you are on your own from there.",
            "critical_failure": "He eats the care note, the sofa arm and the morning post, in that order.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "money": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Take him out for the day",
            "description": "He was the best man at the wedding, after all.",
            "critical_success": "He is asked to open a village fete, and there's a fee. You are his people now.",
            "success": "A long walk, a lot of admirers and a very tired goat.",
            "mild_success": "He walks you, mostly. It's good exercise.",
            "mild_failure": "He will not pass a bus stop without eating the timetable.",
            "failure": "He escapes into the garden centre and it takes all afternoon to catch him.",
            "critical_failure": "He crashes another wedding. You are billed for a three-tier cake.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"fitness": "+S", "social": "+M", "happiness": "+S"},
            "money_lost": {"critical_failure": -150},
            "failure_effects": {"stress": "+XS", "health": "-XS"},
        },
        {
            "label": "Ask a neighbour with a garden",
            "description": "Let someone else look after him.",
            "critical_success": "The neighbour adores him, mows nothing all week and gives you a pie for the privilege.",
            "success": "A lawn, a goat and a willing neighbour. You visit with biscuits.",
            "mild_success": "They agree to two nights. You take the other five.",
            "mild_failure": "They agree, then ring every hour with goat updates.",
            "failure": "They say no, and the goat has already eaten their hedge while you were asking.",
            "critical_failure": "He eats a prize rose. The whole street now knows whose goat it is.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"social": "-M", "stress": "+XS"},
            "standing": {"success": {"neighbours": "+1"}, "critical_success": {"neighbours": "+1"}},
        },
    ],
}
