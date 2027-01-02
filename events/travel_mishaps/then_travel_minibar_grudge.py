# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_travel_minibar_grudge [travel_mishaps/after_travel_minibar_grudge.py]: gather_your_evidence on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_travel_minibar_grudge, when "gather_your_evidence" went well.

EVENT = {
    "id": "then_travel_minibar_grudge",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_travel_minibar_grudge",
        "option": "gather_your_evidence",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "The Case of the Cashews",
    "description": "**Your evidence did not put you with those peanuts**, and the minibar has noticed how thorough you are. It now writes, rather shyly, to ask if you'd help it find out who had the cashews.",
    "options": [
        {
            "label": "Take the case",
            "description": "One last look in the fridge",
            "critical_success": "You crack it: a night porter with a sweet tooth. The minibar is overjoyed and pays you a handsome fee.",
            "success": "You narrow it down to the third floor. It's thrilled.",
            "mild_success": "You find a wrapper and a theory.",
            "mild_failure": "The trail goes cold, like everything in there.",
            "failure": "Your chief suspect turns out to be the minibar.",
            "critical_failure": "You accuse the hotel manager by post, and pay for the solicitor's reply.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Teach it to let go",
            "description": "It's only nuts",
            "critical_success": "It has a long think, forgives everyone and sends you a little bottle of something with a bow.",
            "success": "It says it'll try.",
            "mild_success": "It lets go of the cashews, not the almonds.",
            "mild_failure": "It adds your lecture to the bill.",
            "failure": "It hums at you through the letter, somehow.",
            "critical_failure": "It re-opens the peanuts.",
            "effects": {"stress": "-S", "social": "+XS"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Return to sender",
            "description": "You've done your bit",
            "critical_success": "Back comes a card: 'Understood', with a voucher for any snack you like.",
            "success": "Nothing more arrives.",
            "mild_success": "One last small, chilly postcard.",
            "mild_failure": "It asks if you've something to hide.",
            "failure": "You're added to its list of suspects.",
            "critical_failure": "A crate of empty wrappers arrives, and you have to pay the postage.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
