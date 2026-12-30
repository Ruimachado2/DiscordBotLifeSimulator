# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_super_late_shadow [supernatural/after_super_late_shadow.py]: race_it_to_the_shops on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_super_late_shadow, when "race_it_to_the_shops" went badly.

EVENT = {
    "id": "then_super_late_shadow",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_super_late_shadow",
        "option": "race_it_to_the_shops",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Shadow Champion",
    "description": "**Your race to the shops against your shadow did not go your way.** It has been unbearable since, and this morning it's performing a lap of honour round the kitchen before you've had tea.",
    "options": [
        {
            "label": "Demand a rematch",
            "description": "Noon, when it's short",
            "critical_success": "You win by a mile, and it's so sporting about it that you walk home as one, laughing.",
            "success": "You win. It takes it well enough.",
            "mild_success": "A draw, which it disputes.",
            "mild_failure": "It gets a head start as the sun moves.",
            "failure": "You trip over your own feet, which it's standing on.",
            "critical_failure": "You lose so badly that it takes the lead permanently and you follow it about all day.",
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Congratulate it",
            "description": "Be the bigger one",
            "critical_success": "It's so disarmed that it bows, and from then on it holds doors it can't hold. You feel oddly loved.",
            "success": "It calms down and falls in beside you.",
            "mild_success": "It accepts, then does one more lap.",
            "mild_failure": "It wants a speech.",
            "failure": "It thinks you're being sarcastic. Were you?",
            "critical_failure": "It grows to the size of the house to receive your praise properly, and you can't find the light.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Draw the curtains",
            "description": "No sun, no champion",
            "critical_success": "You have a long, dim, blissful lie-in, and it has got over itself by the time you wake.",
            "success": "Peace and gloom. Lovely.",
            "mild_success": "It fades, muttering in gesture.",
            "mild_failure": "It appears by the fridge light.",
            "failure": "You stub your toe in the dark.",
            "critical_failure": "It recruits the shadows of the furniture and they all jeer.",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-XS"},
        },
    ],
}
