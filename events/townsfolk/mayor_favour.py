# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   town_mayor_expenses [townsfolk/mayor_expenses.py]: take_them_to_the_paper on a win (in 15 to 30 days)
# --- End of story links ---

# The new mayor remembers who put him there.

EVENT = {
    "id": "town_plumtree_favour",
    "followup_only": True,
    "once": True,
    "after": {
        "event": "town_mayor_expenses",
        "option": "take_them_to_the_paper",
        "outcome": "win",
        "in_days": [15, 30],
    },
    "conditions": {"flags": ["new_mayor"]},
    "title": "Mayor Plumtree Remembers",
    "description": "**Mayor Plumtree** asks you to tea. He says he wouldn't have the chain without you, and that this is the sort of thing he only says once.",
    "options": [
        {
            "label": "Ask him for something for the street",
            "description": "Lamps, bins, anything.",
            "critical_success": "New lamps, new bins and a bench. The street thinks you're a wizard.",
            "success": "The bins are emptied twice a week from now on.",
            "mild_success": "One lamp. A good one.",
            "mild_failure": "He forms a working group.",
            "failure": "He thinks you're asking for yourself and says so to people.",
            "critical_failure": "He gives the street a car park where the green was.",
            "standing": {
                "success": {"neighbours": "+2"},
                "critical_success": {"neighbours": "+3"},
                "mild_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-3"},
            },
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Ask him for something for you",
            "description": "You did the work.",
            "critical_success": "You're made Honorary Inspector of Ribbons, with a small wage and no work.",
            "success": "A tidy grant arrives, for 'services to openness'.",
            "mild_success": "A voucher, and a pen.",
            "mild_failure": "A tote bag.",
            "failure": "He looks disappointed, and the tea ends early.",
            "critical_failure": "He has you audited, to show he has no favourites.",
            "conduct": "selfish",
            "standing": {"failure": {"council": "-1"}, "critical_failure": {"council": "-2"}},
            "effects": {"money": "+L"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Just have the tea",
            "description": "It's good tea.",
            "critical_success": "He's so relieved that he gives you the good biscuits, the tin and a friend for life.",
            "success": "A lovely hour.",
            "mild_success": "Nice tea. Long stories.",
            "mild_failure": "He talks about drains until dark.",
            "failure": "You drop the civic china.",
            "critical_failure": "You sit on the chain and bend the duck.",
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
