# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_parents_race [sports_and_competitions/parents_race.py]: run_it_properly on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows sport_parents_race, when "run_it_properly" went badly.

EVENT = {
    "id": "after_sport_parents_race_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "sport_parents_race",
        "option": "run_it_properly",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Portraits by the Reception Class",
    "description": "The reception class saw you take the grown-ups' race very seriously and **go badly wrong**. They have now painted it. Twenty-six pictures of your face are up in the school hall, and you're invited to the opening.\n\nSome of the paintings have captions.",
    "options": [
        {
            "label": "Go, and be nice about it",
            "key": "attend_with_good_grace",
            "description": "Admire every single one.",
            "critical_success": "You praise each artist in turn. By the end they've made you a medal out of a jar lid, and you treasure it.",
            "success": "You laugh in all the right places. You're a school favourite now.",
            "mild_success": "You smile through it, and only one child asks you to do it again.",
            "mild_failure": "You pick up the wrong end of a painting and offend its maker.",
            "failure": "They want a re-enactment. You give one, and it hurts.",
            "critical_failure": "You sit on a tiny chair, it gives way, and they rush for more paint.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Explain what really happened",
            "key": "set_the_record_straight",
            "description": "Give a short talk on what happened.",
            "critical_success": "Your talk on getting back up again is so good that the headteacher has tears in her eyes.",
            "success": "The children accept your version, more or less.",
            "mild_success": "They listen politely, then paint you giving the talk.",
            "mild_failure": "A very small child corrects you on three points.",
            "failure": "You get heated about the man with the stopwatch.",
            "critical_failure": "The talk ends in a chant, and the chant has a rude rhyme for your name.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": 20},
            "checks": {"social": 1},
        },
        {
            "label": "Train for next year",
            "description": "They'll paint a winner.",
            "critical_success": "You find you love it. By the week's end you're springing about like a hare, and the painters will need gold paint.",
            "success": "A good week's running. You feel much better about everything.",
            "mild_success": "You manage two laps and a long sit down.",
            "mild_failure": "The children come to watch, with clipboards.",
            "failure": "Your shoelaces come undone and trip you, outside the school.",
            "critical_failure": "You strain something doing lunges and there's a new painting by Friday.",
            "effects": {"fitness": "+M"},
            "failure_effects": {"health": "-S", "happiness": "-S"},
            "checks": {"fitness": 1},
        },
    ],
}
