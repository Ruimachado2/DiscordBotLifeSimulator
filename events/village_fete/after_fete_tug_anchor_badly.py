# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fete_tug_anchor [village_fete/tug_anchor.py]: dig_your_heels_in on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows fete_tug_anchor, when "dig_your_heels_in" went badly.

EVENT = {
    "id": "after_fete_tug_anchor_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fete_tug_anchor",
        "option": "dig_your_heels_in",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Consolation Pie",
    "description": "After the way your team was hauled about with you at the back, the next village has sent round **a consolation pie**. It's addressed to 'The Anchor' and it's the size of a paddling pool.\n\nYou can't tell whether it's kindness or gloating.",
    "options": [
        {
            "label": "Eat it with the team",
            "description": "Gather round with forks.",
            "critical_success": "It's magnificent. Spirits soar, and the team swears to follow you anywhere, even back into the mud.",
            "success": "A splendid feed and no hard feelings.",
            "mild_success": "Very tasty, though mostly crust.",
            "mild_failure": "There's not enough to go round and you do the cutting.",
            "failure": "It's been out in the sun. So have your insides.",
            "critical_failure": "Baked in the middle is a rude message and a great deal of mustard.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Return it with interest",
            "description": "Bake them a bigger one.",
            "critical_success": "Yours is so good that their captain weeps and surrenders the cup on the spot.",
            "success": "They're impressed, and admit it.",
            "mild_success": "It's edible, which they concede.",
            "mild_failure": "It sags in the middle on their doorstep.",
            "failure": "You burn it black and waste all those ingredients.",
            "critical_failure": "Your oven gives up, and so does the dish.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Study their formation",
            "description": "There must be a secret in the crust.",
            "critical_success": "You work out their whole technique from the pie's structure, and you're hailed as a genius of the rope.",
            "success": "You learn something about weight and spacing.",
            "mild_success": "You learn mostly about gravy.",
            "mild_failure": "You stare until it goes cold.",
            "failure": "You give yourself indigestion in the name of science.",
            "critical_failure": "Their spy sees your notes, and they send round a second, ruder pie.",
            "effects": {"intelligence": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+S", "health": "-S"},
            "checks": {"intelligence": 1},
        },
    ],
}
