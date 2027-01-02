# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   faction_appliances_revolt [factions/appliances_revolt.py]: live_off_grid_for_a_while on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows faction_appliances_revolt, when "live_off_grid_for_a_while" went badly.

EVENT = {
    "id": "after_faction_appliances_revolt",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "faction_appliances_revolt",
        "option": "live_off_grid_for_a_while",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Peace Talks by Candlelight",
    "description": "Your attempt to **live without the appliances** went badly, and they know it. A slip of paper pokes out of the toaster. It says, in crumbs and poor spelling, that they are prepared to discuss terms.",
    "options": [
        {
            "label": "Apologise to everything",
            "description": "Start with the kettle.",
            "critical_success": "The kettle boils with joy, and the whole kitchen forgives you with a full roast dinner.",
            "success": "They accept, and the hot water returns.",
            "mild_success": "Most of them forgive you. The iron wants time.",
            "mild_failure": "The fridge is not ready to hear it.",
            "failure": "You apologise to the wrong toaster.",
            "critical_failure": "You call the washing machine 'the washer' and the talks fail in a mess of bubbles.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "conduct": "kind",
            "standing": {
                "critical_success": {"appliances": "+2"},
                "success": {"appliances": "+1"},
                "mild_success": {"appliances": "+1"},
            },
        },
        {
            "label": "Offer a day off",
            "description": "Each of them, one a week.",
            "critical_success": "They're so delighted that they also descale themselves.",
            "success": "A fair deal. The lights stop saying rude things.",
            "mild_success": "Agreed, though they all choose the same day.",
            "mild_failure": "They want two days.",
            "failure": "They take all seven at once.",
            "critical_failure": "They take the day off and go out, leaving your door open and your money gone with a passing stranger.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_success": {"appliances": "+1"}, "success": {"appliances": "+1"}},
        },
        {
            "label": "Don't give in easily",
            "key": "drive_a_hard_bargain",
            "description": "You've survived this long.",
            "critical_success": "They're impressed by your courage and give in on every point.",
            "success": "You get the fridge back with no conditions.",
            "mild_success": "You get the fridge back, on Tuesdays.",
            "mild_failure": "The toaster withdraws the note.",
            "failure": "The boiler joins the strike.",
            "critical_failure": "Every plug in the house spits you out.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"social": 1},
            "standing": {"failure": {"appliances": "-1"}, "critical_failure": {"appliances": "-1"}},
        },
    ],
}
