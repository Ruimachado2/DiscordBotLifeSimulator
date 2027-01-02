# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wx_frog_shower [weather/frog_shower.py]: ask_what_they_want on a win (in 5 to 12 days)
# May book:
#   wx_ditch_opening [weather/ditch_opening.py]: speak_for_them on a big win (in 5 to 14 days)
# --- End of story links ---

# The Frogs' Day at the Town Hall

EVENT = {
    "id": "wx_frog_petition",
    "faction": "council",
    "after": {
        "event": "wx_frog_shower",
        "option": "ask_what_they_want",
        "outcome": "win",
        "in_days": [5, 12],
    },
    "once": True,
    "title": "The Frogs' Day at the Town Hall",
    "description": "The frogs from the shower are at your door in a damp, neat line. They're taking their demands to the town hall, and you're the only person who ever asked what they were.",
    "options": [
        {
            "label": "Speak for them",
            "description": "Stand up at the council meeting.",
            "critical_success": "You win every vote. The frogs cheer for a full quarter of an hour.",
            "success": "The council grants them a ditch and a half. Both sides thank you.",
            "mild_success": "They're promised a meeting to think about it.",
            "mild_failure": "You say 'spoon' instead of 'spawn' and everyone stops listening.",
            "failure": "A frog heckles you throughout.",
            "critical_failure": "You tread on the leader of the frogs. Only slightly. It's enough.",
            "critical_failure_effects": {"social": -20},
            "effects": {"social": "+L", "intelligence": "+S"},
            "difficulty": "hard",
            "sets": {"rep": {"frogs": "+2"}},
            "failure_sets": {"rep": {"frogs": "-1"}},
        },
        {
            "label": "Carry them there in a washing-up bowl",
            "description": "Just a lift.",
            "critical_success": "Such a smooth ride that they strike a tiny medal for you.",
            "success": "All arrived, and none spilled.",
            "mild_success": "You arrive with most of them.",
            "mild_failure": "The bowl has a crack.",
            "failure": "They're sent home for not having an appointment.",
            "critical_failure": "You take a corner too fast into Mayor {mayor}.",
            "effects": {"fitness": "+S", "happiness": "+S"},
            "sets": {"rep": {"frogs": "+1"}},
            "failure_sets": {"rep": {"frogs": "-1"}},
        },
        {
            "label": "Tip off the council",
            "description": "So they're ready.",
            "critical_success": "The council is so well prepared that it gives the frogs everything, and you a letter of praise.",
            "success": "Chairs are set out, with saucers of water. A polite morning.",
            "mild_success": "The council puts up a small sign.",
            "mild_failure": "They lock the doors, and the frogs know who rang.",
            "failure": "You're kept on hold until the march is over.",
            "critical_failure": "The council sends you the bill for the saucers, and the frogs give you a hard stare.",
            "effects": {"stress": "-S"},
            "difficulty": "easy",
            "sets": {"rep": {"council": "+1", "frogs": "-1"}},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
