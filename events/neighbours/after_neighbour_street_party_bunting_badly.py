# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_street_party_bunting [neighbours/street_party_bunting.py]: suggest_a_compromise on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_street_party_bunting, when "suggest_a_compromise" went badly.

EVENT = {
    "id": "after_neighbour_street_party_bunting_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_street_party_bunting",
        "option": "suggest_a_compromise",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Bunting, Round Two",
    "description": "Your **bunting compromise** did nobody's mood much good. The two ladder holders now want you to settle the next great matter: where the trestle table goes at Sunday's street supper.",
    "options": [
        {
            "label": "Pick a spot and stick",
            "description": "No compromise this time",
            "critical_success": "You point with such certainty that both carry the table there at once, and later call it genius.",
            "success": "You choose. They grumble, then settle down happily.",
            "mild_success": "Your spot is accepted, on a slope.",
            "mild_failure": "Both say they'd have chosen it too, but differently.",
            "failure": "It's on a drain, and the sausage rolls find out.",
            "critical_failure": "The table goes down across a driveway and a car wants out in the middle of the trifle.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Make them settle it",
            "description": "Hand them a coin",
            "critical_success": "They laugh, shake hands over the coin and give it to you to keep, along with cake.",
            "success": "The coin decides. Both accept its wisdom.",
            "mild_success": "Best of three, then five, then nine.",
            "mild_failure": "The coin lands on its edge.",
            "failure": "The coin goes down a grate and they blame you.",
            "critical_failure": "They unite in outrage that you wouldn't choose, and seat you by the bins.",
            "effects": {"intelligence": "+XS", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Go home quietly",
            "description": "Retire from diplomacy",
            "critical_success": "A plate of party food appears on your step with a note saying you were right all along.",
            "success": "You watch from the window with your feet up. Bliss.",
            "mild_success": "You hear the argument perfectly from indoors.",
            "mild_failure": "A small child is sent to fetch you.",
            "failure": "They decide it's your table now and leave it in your hall.",
            "critical_failure": "Both ladders appear at your window.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
