# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_geese_front_step [geese/after_geese_front_step.py]: study_the_standing_orders on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_geese_front_step, when "study_the_standing_orders" went well.

EVENT = {
    "id": "then_geese_front_step",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_geese_front_step",
        "option": "study_the_standing_orders",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Clerk to the Committee",
    "description": "Your **knowledge of the goose meeting rules** impressed the committee more than you knew. A muddy letter offers you the job of Acting Clerk. The work is 'mostly footprints'.",
    "options": [
        {
            "label": "Accept the post",
            "description": "Write the meeting notes.",
            "critical_success": "Your meeting notes are so clear that they pay you in old coins, which turn out to be worth something.",
            "success": "A quiet meeting, neatly written down.",
            "mild_success": "You get most of it down between hisses.",
            "mild_failure": "Item three lasts until dark.",
            "failure": "You write down a decision that was never made.",
            "critical_failure": "You tread across the only copy of the rules and are sent the cleaning bill.",
            "effects": {"intelligence": "+M", "social": "+S", "stress": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Tidy up the rules",
            "description": "Some of them contradict.",
            "critical_success": "You cut eight pages of nonsense and are hailed as the greatest mind to visit the pond.",
            "success": "They adopt your changes by a clear majority.",
            "mild_success": "They accept one change, a comma.",
            "mild_failure": "Rule one says rules can't be changed.",
            "failure": "They suspect a plot.",
            "critical_failure": "You're tried under the old rules and the new ones at once.",
            "effects": {"intelligence": "+L"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Decline with a rule",
            "description": "Find one that lets you off.",
            "critical_success": "You cite it so elegantly that they excuse you and bow.",
            "success": "Rule twelve works. You're free.",
            "mild_success": "You're excused until the autumn.",
            "mild_failure": "The rule you cite says the opposite.",
            "failure": "You're made Deputy Acting Clerk instead.",
            "critical_failure": "They say that refusing is a job too, and you now have it, on your own doorstep.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 20},
            "standing": {"critical_failure": {"geese": "-1"}},
        },
    ],
}
