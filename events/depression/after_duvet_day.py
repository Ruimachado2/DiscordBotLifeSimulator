# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   duvet_day [depression/duvet_day.py]: stay_in_bed on a win (in 2 to 8 days)
# --- End of story links ---

# Follows duvet_day, when "stay_in_bed" went well.

EVENT = {
    "id": "after_duvet_day",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "duvet_day",
        "option": "stay_in_bed",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["depressed"]},
    "title": "The Duvet Makes an Offer",
    "description": "That day you **let the duvet win** did you no harm at all. The duvet has noticed. This morning it has wrapped itself round your ankles and seems to be proposing a regular arrangement.",
    "options": [
        {
            "label": "Get up anyway",
            "description": "Thank it, and swing your legs out.",
            "critical_success": "You're up, washed and out in the sunshine before nine, and you feel like a new person.",
            "success": "You get up, make tea and do one useful thing.",
            "mild_success": "You get as far as the armchair, duvet and all. Progress.",
            "mild_failure": "You get up, trip on it and go back.",
            "failure": "It wins the tug of war.",
            "critical_failure": "You roll out of bed wrapped like a sausage and hit every stair.",
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Agree to Sundays",
            "description": "A sensible, written deal.",
            "critical_success": "Sundays become glorious, and the rest of the week is easier for having one to look forward to.",
            "success": "The duvet accepts, and you both stick to it.",
            "mild_success": "It accepts, but tries its luck on Saturdays.",
            "mild_failure": "It wants Mondays too.",
            "failure": "You oversleep the very next morning.",
            "critical_failure": "It takes the deal as written for every day, small print and all.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Take it for a walk",
            "description": "It never gets out.",
            "critical_success": "A passer-by admires your 'cloak', and the fresh air does you both the world of good.",
            "success": "You shuffle round the block and come back brighter.",
            "mild_success": "You get to the gate and back.",
            "mild_failure": "It drags in every puddle.",
            "failure": "A dog sits on the end and won't move.",
            "critical_failure": "The wind takes the duvet and you chase it through the market in your socks.",
            "effects": {"health": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"health": 1},
        },
    ],
}
