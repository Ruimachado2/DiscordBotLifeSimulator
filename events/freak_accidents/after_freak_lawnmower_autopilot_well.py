# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_lawnmower_autopilot [freak_accidents/lawnmower_autopilot.py]: stand_on_a_garden_chair on a win (in 2 to 8 days)
# --- End of story links ---

# Follows freak_lawnmower_autopilot, when "stand_on_a_garden_chair" went well.

EVENT = {
    "id": "after_freak_lawnmower_autopilot_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_lawnmower_autopilot",
        "option": "stand_on_a_garden_chair",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Living Statue",
    "description": "Waiting out that lawnmower on a garden chair taught you that you can stand extremely still for a very long time. The seafront's **living statue contest** is on Saturday, and there's a cash prize.",
    "options": [
        {
            "label": "Paint yourself bronze",
            "description": "Go the whole way.",
            "critical_success": "You don't move a hair for three hours, win first prize and frighten a councillor delightfully.",
            "success": "A fine statue and a handful of coins.",
            "mild_success": "You wobble once and still place.",
            "mild_failure": "A sneeze ruins everything.",
            "failure": "The paint itches and you flee.",
            "critical_failure": "A gull settles on your head, you shriek, and you owe the hire shop for the toga.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Be a statue on a chair",
            "description": "Stick with what you know.",
            "critical_success": "'Person Versus Mower' is called a great work of modern art and takes the prize.",
            "success": "The judges like its honesty. A small prize is yours.",
            "mild_success": "A polite mention.",
            "mild_failure": "The judges think you're just waiting for someone.",
            "failure": "The chair leg sinks and over you go.",
            "critical_failure": "The chair collapses and takes the next statue with it.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": "-S"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Just watch",
            "description": "Buy a cone and admire the others.",
            "critical_success": "You spot a statue about to topple, catch him and get half his prize as thanks.",
            "success": "A sunny afternoon of people standing still.",
            "mild_success": "Nice enough, though your ice cream melts.",
            "mild_failure": "You stare so hard a statue complains.",
            "failure": "You knock over a collecting hat and have to make it good.",
            "critical_failure": "You lean on a real statue, which was a man, and you both go in the flower bed.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-XS"},
        },
    ],
}
