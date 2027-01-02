# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_last_loaf [geese/last_loaf.py]: offer_to_halve_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows geese_last_loaf, when "offer_to_halve_it" went badly.

EVENT = {
    "id": "after_geese_last_loaf",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "geese_last_loaf",
        "option": "offer_to_halve_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "More Trouble Over a Loaf",
    "description": "Your attempt to **halve the last loaf with a goose** ended badly. The shop assistant has emerged from the back at last and posted you a note: the goose is in again on Friday, and would you like to sort this out?",
    "options": [
        {
            "label": "Bake it a loaf",
            "description": "From your own oven.",
            "critical_success": "A golden loaf. The goose taps it, listens, and declares the matter closed with honour.",
            "success": "A good, honest loaf, accepted with a nod.",
            "mild_success": "It's a bit dense, but the effort counts.",
            "mild_failure": "It doesn't rise.",
            "failure": "It comes out black.",
            "critical_failure": "The oven smokes so badly that the goose hears about it, and so does your wallet.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "mild_success": {"geese": "+1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Buy two loaves",
            "description": "Arrive early.",
            "critical_success": "You get there at dawn and give the goose both. It takes one and pays you for it, more than it cost.",
            "success": "One each, and no silence at all.",
            "mild_success": "One each, though yours is the squashed one.",
            "mild_failure": "They're sold out.",
            "failure": "The goose takes both.",
            "critical_failure": "You're seen carrying two loaves away and accused of hoarding.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-XS",
                "failure": "-XS",
            },
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "critical_failure": {"geese": "-1"},
            },
        },
        {
            "label": "Argue your case",
            "description": "You were there first, or near enough.",
            "critical_success": "You argue so well that the goose concedes the point and, astonishingly, respects you for it.",
            "success": "You find an agreement you can both accept.",
            "mild_success": "You both accept that you don't agree.",
            "mild_failure": "The goose has brought witnesses.",
            "failure": "The goose hisses much louder than you in the bread aisle.",
            "critical_failure": "Forty geese answer one honk, and you shop elsewhere now.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-XS"},
            "checks": {"social": 1},
            "standing": {"failure": {"geese": "-1"}, "critical_failure": {"geese": "-2"}},
        },
    ],
}
