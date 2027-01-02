# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   allot_compost [allotments/compost.py]: write_it_a_strong_letter on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows allot_compost, when "write_it_a_strong_letter" went badly.

EVENT = {
    "id": "after_allot_compost_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "allot_compost",
        "option": "write_it_a_strong_letter",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "adult",
        "senior",
    ],
    "title": "The Warmest Spot on the Allotments",
    "description": "Your strong letter did nothing to calm that compost heap. The weather has turned very cold, and people from the allotments are **gathering round it** with folding chairs.",
    "options": [
        {
            "label": "Join the circle",
            "description": "Bring a flask",
            "critical_success": "Warm knees, good stories and a heap that hums along. You're given armfuls of spare veg.",
            "success": "A very cosy afternoon. The heap only burps once.",
            "mild_success": "You're warm on one side and have a faint smell for the rest of the day.",
            "mild_failure": "You get the chair nearest the heap. Nobody else wanted it.",
            "failure": "The heap hiccups at you in particular.",
            "critical_failure": "Your chair sinks. It takes four people and a hoe to get you back.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-XS", "stress": 15},
            "checks": {"social": 1},
        },
        {
            "label": "Turn it, finally",
            "description": "Someone has to",
            "critical_success": "The heap sighs with relief and settles. Underneath is the best compost in the county.",
            "success": "Turned. It seems much happier.",
            "mild_success": "You turn half. The other half watches.",
            "mild_failure": "You turn it over your own rubber boots.",
            "failure": "The fork goes in and doesn't come back.",
            "critical_failure": "The heap erupts, politely but thoroughly, and you're wearing most of it.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
            "money_lost": {"failure": "-XS"},
            "critical_failure_effects": {"social": -30},
        },
        {
            "label": "Bake potatoes in it",
            "description": "It'd be a waste not to",
            "critical_success": "Perfect baked potatoes all round. There's talk of putting up a plaque.",
            "success": "Slow but delicious. Everyone has seconds.",
            "mild_success": "Warm in the middle, crunchy elsewhere.",
            "mild_failure": "You can't find where you put them.",
            "failure": "They taste powerfully of compost.",
            "critical_failure": "The heap keeps the potatoes and gives you back a sprout.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": -15},
            "conduct": "kind",
        },
    ],
}
