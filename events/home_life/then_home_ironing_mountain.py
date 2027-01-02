# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_home_ironing_mountain [home_life/after_home_ironing_mountain.py]: wear_the_creases_with_pride on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_home_ironing_mountain, when "wear_the_creases_with_pride" went well.

EVENT = {
    "id": "then_home_ironing_mountain",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_home_ironing_mountain",
        "option": "wear_the_creases_with_pride",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Crumpled Look",
    "description": "You went out in your creases and nobody held it against you. Now a few people would like **advice on looking that relaxed**.",
    "options": [
        {
            "label": "Give a styling lesson",
            "description": "Crumpling is an art",
            "critical_success": "Your class is packed, the look sweeps the town and a shop slips you a fee to stand in its window.",
            "success": "They leave nicely creased and very grateful.",
            "mild_success": "Two of them get it. One just looks tired.",
            "mild_failure": "Somebody irons theirs out of habit.",
            "failure": "They all look as if they've slept in a hedge, and blame you.",
            "critical_failure": "The demonstration ends with you unable to get out of a cardigan.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Iron it all at last",
            "description": "Stop while it's still in fashion",
            "critical_success": "The mountain is gone by teatime, and at the bottom is a banknote you'd given up on.",
            "success": "Everything is pressed. You feel like a new person.",
            "mild_success": "You get through half, which is half more than usual.",
            "mild_failure": "You iron one shirt three times and stop.",
            "failure": "You leave a shiny iron-shaped mark on your favourite top.",
            "critical_failure": "The iron burns the carpet and ruins your afternoon.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Admit it was laziness",
            "description": "No look, just a mountain",
            "critical_success": "They find your honesty so refreshing that one of them offers to come round and iron with you, and it's a lovely afternoon.",
            "success": "They laugh and like you all the more.",
            "mild_success": "They laugh, a bit disappointed.",
            "mild_failure": "They don't believe you and ask again.",
            "failure": "They think you're keeping the secret to yourself.",
            "critical_failure": "They say it showed all along.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
        },
    ],
}
