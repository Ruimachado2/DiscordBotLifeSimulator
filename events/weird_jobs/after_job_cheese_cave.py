# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_cheese_cave [weird_jobs/cheese_cave.py]: sing_them_lullabies on a win (in 2 to 8 days)
# May book:
#   then_job_cheese_cave [weird_jobs/then_job_cheese_cave.py]: record_yourself_for_the_cave on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows job_cheese_cave, when "sing_them_lullabies" went well.

EVENT = {
    "id": "after_job_cheese_cave",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "job_cheese_cave",
        "option": "sing_them_lullabies",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Cheese Misses You",
    "description": "**Your lullabies settled the cheeses beautifully**, and now they won't ripen for anyone else. Gwen has driven down from the hills with a small, restless wheel of cheddar in a basket.",
    "options": [
        {
            "label": "Sing it to sleep",
            "description": "Softly does it.",
            "critical_success": "It ripens before your eyes into the finest cheddar ever made, and Gwen pays you handsomely.",
            "success": "It drifts off, and so do you, gloriously. Gwen leaves something for your trouble.",
            "mild_success": "It sleeps through two verses and wakes on the high note.",
            "mild_failure": "It wants the one about the cow, and you don't know it.",
            "failure": "It won't settle and you're hoarse by midnight.",
            "critical_failure": "Every cheese in your kitchen wakes up and joins the queue.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Record yourself for the cave",
            "description": "One voice, working all day.",
            "critical_success": "The recording is a big success. Gwen pays you for every time she plays it, in advance.",
            "success": "The cave ripens nicely to your recorded voice.",
            "mild_success": "It works until the bit where you cough.",
            "mild_failure": "You record over it with the sound of the kettle.",
            "failure": "The cheeses can tell, and sulk.",
            "critical_failure": "The recording gets stuck on one line and the stilton falls apart.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Eat a tiny corner",
            "description": "It looks ready.",
            "critical_success": "It tastes of pure calm, and you feel wonderful for the rest of the week.",
            "success": "Delicious. Gwen pretends not to see.",
            "mild_success": "Nice, though Gwen notices the missing bit.",
            "mild_failure": "It's far too young and tells you so.",
            "failure": "You feel sleepy and miss your dinner.",
            "critical_failure": "Gwen is horrified, and the basket goes very quiet.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "conduct": "selfish",
        },
    ],
}
