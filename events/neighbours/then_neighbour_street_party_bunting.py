# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_neighbour_street_party_bunting [neighbours/after_neighbour_street_party_bunting.py]: judge_them_honestly on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_neighbour_street_party_bunting, when "judge_them_honestly" went well.

EVENT = {
    "id": "then_neighbour_street_party_bunting",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_neighbour_street_party_bunting",
        "option": "judge_them_honestly",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Judge for Hire",
    "description": "Your honest verdict on the trifles has earned you a name. Now {vicar}, the vicar, would like you to **judge the jam** at the summer show.",
    "options": [
        {
            "label": "Taste every jar",
            "description": "No favourites",
            "critical_success": "Your notes are so fair and kind that every jam maker cheers, and you take home a box full of the best jars.",
            "success": "A clean result and a happy tent.",
            "mild_success": "One of the jam makers is very hurt.",
            "mild_failure": "By jar twenty they all taste of red.",
            "failure": "You give first prize to the sample spoon.",
            "critical_failure": "You knock over the whole table, and pay for a great deal of jam.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Give everyone a rosette",
            "description": "No losers today",
            "critical_success": "It goes down so well that the whole tent hugs, and someone slips you a jar of the good stuff.",
            "success": "Smiles all round.",
            "mild_success": "The serious jam makers look pained.",
            "mild_failure": "You run out of rosettes.",
            "failure": "They insist on knowing who really won.",
            "critical_failure": "The two bunting neighbours arrive and say it was all a cheat.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Recommend a proper expert",
            "description": "Stop while people trust you",
            "critical_success": "The expert you find is so good that the show pays you a finder's fee.",
            "success": "They thank you and let you enjoy the fair.",
            "mild_success": "You end up as the expert's assistant.",
            "mild_failure": "The expert doesn't turn up.",
            "failure": "The expert is one of the trifle cooks.",
            "critical_failure": "The expert bites a fake wax apple, and you are blamed.",
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_effects": {"stress": 20},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
