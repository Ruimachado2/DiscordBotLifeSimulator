# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_radio_mystery_voice [local_radio/after_radio_mystery_voice.py]: guess_wildly_and_with_confidence on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_radio_mystery_voice, when "guess_wildly_and_with_confidence" went badly.

EVENT = {
    "id": "then_radio_mystery_voice",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_radio_mystery_voice",
        "option": "guess_wildly_and_with_confidence",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Wild Guesser Wanted",
    "description": "Your wild guess at the Mystery Voice was wrong, out loud and on air. Puddle FM has had letters, and wants you to **be the next Mystery Voice**.",
    "options": [
        {
            "label": "Disguise your voice",
            "description": "A sock over the phone",
            "critical_success": "Nobody gets it for a fortnight, and you're paid for every day of it.",
            "success": "A fine disguise and a small fee.",
            "mild_success": "They guess you by Thursday.",
            "mild_failure": "You sound exactly like yourself with a sock.",
            "failure": "The sock goes down the back of the radiator.",
            "critical_failure": "You cough, shout your own name and break the phone.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Just say the words",
            "description": "No tricks",
            "critical_success": "Your natural voice charms the county, and the station asks you to read the tide times, for money.",
            "success": "A nice clear reading. Callers guess happily.",
            "mild_success": "The first caller gets it, kindly.",
            "mild_failure": "The first caller says 'that wrong one from before'.",
            "failure": "You get the words wrong five times.",
            "critical_failure": "You get stuck saying goodbye, and it becomes the jingle.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S", "happiness": "-XS"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Turn them down",
            "description": "Your guessing days are over",
            "critical_success": "They send a mug anyway, with a very generous note.",
            "success": "They take it well and play you a song.",
            "mild_success": "They ask twice more.",
            "mild_failure": "They use your old wrong guess to advertise the show.",
            "failure": "They get somebody to impersonate you.",
            "critical_failure": "They make 'who refused us?' the new competition.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 20, "social": "-S"},
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}
