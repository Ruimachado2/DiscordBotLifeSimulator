# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_drill_practice [geese/drill_practice.py]: sit_and_watch_politely on a win (in 2 to 8 days)
# --- End of story links ---

# Follows geese_drill_practice, when "sit_and_watch_politely" went well.

EVENT = {
    "id": "after_geese_drill_practice",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "geese_drill_practice",
        "option": "sit_and_watch_politely",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Reviewing Officer",
    "description": "You **watched the geese marching** without upsetting any of them, which is unusual. A card now arrives, stamped with a webbed foot. Sunday is the Grand Parade, and there's a chair for you beside the spot where the geese salute.",
    "options": [
        {
            "label": "Take the salute",
            "description": "Sit up straight.",
            "critical_success": "You salute so well that the parade goes round twice, and a bag of old coins is left by your chair.",
            "success": "A splendid parade and not one blunder.",
            "mild_success": "You salute a bit late, but with feeling.",
            "mild_failure": "You salute the wrong row of geese.",
            "failure": "You wave, which is not the same thing.",
            "critical_failure": "Your chair folds up during the serious part, and all the geese stop to look.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "mild_success": {"geese": "+1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Bring refreshments",
            "description": "Marching is thirsty work.",
            "critical_success": "Your crusts and water are the talk of the flock.",
            "success": "Sixty grateful geese and one empty basket.",
            "mild_success": "There isn't quite enough to go round.",
            "mild_failure": "You bring orange squash, which puzzles them.",
            "failure": "The geese at the front leave their places to get your sandwiches.",
            "critical_failure": "You bring an egg sandwich. You should not have brought egg.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Join the back row",
            "description": "Left wheel. Right wheel.",
            "critical_success": "You keep perfect step, and the one in charge gives you a feather for it.",
            "success": "A brisk, healthy morning's marching.",
            "mild_success": "You're half a beat behind all day.",
            "mild_failure": "Your knees can't manage the step.",
            "failure": "You turn left alone.",
            "critical_failure": "You trip the back row, which trips the next, all the way to the front.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "critical_failure": {"geese": "-2"},
            },
        },
    ],
}
