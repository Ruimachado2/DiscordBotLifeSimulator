# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_minibar_grudge [travel_mishaps/minibar_grudge.py]: argue_with_it on a loss (in 2 to 8 days)
# May book:
#   then_travel_minibar_grudge [travel_mishaps/then_travel_minibar_grudge.py]: gather_your_evidence on a win (in 2 to 8 days)
# --- End of story links ---

# Follows travel_minibar_grudge, when "argue_with_it" went badly.

EVENT = {
    "id": "after_travel_minibar_grudge",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "travel_minibar_grudge",
        "option": "argue_with_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "The Minibar Writes",
    "description": "**You argued with that minibar and came off worse.** It hasn't finished. A small, chilly envelope has arrived at your home, marked PEANUTS: FINAL REMINDER.",
    "options": [
        {
            "label": "Send it a bag of peanuts",
            "description": "Return the goods.",
            "critical_success": "The minibar is so touched to get actual peanuts that it cancels everything and sends a refund.",
            "success": "The debt is paid in peanuts. It sends a tiny receipt.",
            "mild_success": "It accepts, but counts them and finds you two short.",
            "mild_failure": "It wanted the 2019 ones.",
            "failure": "The peanuts come back with a bill for postage.",
            "critical_failure": "It charges interest on the new peanuts too.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Gather your evidence",
            "description": "Where were you in 2019?",
            "critical_success": "You find proof you were nowhere near, and the minibar pays you compensation in crisps and cash.",
            "success": "An old photo clears your name.",
            "mild_success": "Your evidence shows you eating something, but probably not peanuts.",
            "mild_failure": "All you can find from 2019 is a bus ticket and a regret.",
            "failure": "Your own photos show peanuts.",
            "critical_failure": "The minibar uses your photo album as exhibit A, then B to Z.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": 15},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Put it in the freezer",
            "description": "Fight cold with cold.",
            "critical_success": "The letter freezes solid, and so does the whole problem. You hear nothing more.",
            "success": "A peaceful spell, and fresh peas on top.",
            "mild_success": "It's quiet, but the freezer now reads out bills.",
            "mild_failure": "Your own fridge takes its side.",
            "failure": "The kitchen locks you out until breakfast.",
            "critical_failure": "Every appliance in the house hears about the peanuts.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"appliances": "-2"}},
        },
    ],
}
