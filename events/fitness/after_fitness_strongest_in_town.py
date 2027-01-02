# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_strongest_in_town [fitness/strongest_in_town.py]: carry_the_grandmothers on a win (in 2 to 8 days)
# --- End of story links ---

# Follows fitness_strongest_in_town, when "carry_the_grandmothers" went well.

EVENT = {
    "id": "after_fitness_strongest_in_town",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fitness_strongest_in_town",
        "option": "carry_the_grandmothers",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "The Grandmothers Ring",
    "description": "You **carried two grandmothers up the hill**, and they have not forgotten those arms. They've rung. There's a sideboard, a very steep staircase and a promise of pie.",
    "options": [
        {
            "label": "Move the sideboard",
            "description": "Lift with the knees.",
            "critical_success": "Up it goes without a scratch. In the back of a drawer they find old savings and insist you take a share.",
            "success": "The sideboard arrives safely, and the pie is superb.",
            "mild_success": "It's up, after some bumps against the stair rail.",
            "mild_failure": "It sticks halfway and you eat your pie on the stairs.",
            "failure": "It slides back down and takes the pie with it.",
            "critical_failure": "A leg comes off, along with some of their wallpaper, and you feel obliged to pay.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": 15},
            "checks": {"fitness": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Organise helpers",
            "description": "Many hands.",
            "critical_success": "Your team does it in minutes, and the whole street stays for pie.",
            "success": "It's a jolly job, shared out.",
            "mild_success": "Only one helper turns up, but they're keen.",
            "mild_failure": "Your helpers eat the pie first.",
            "failure": "Everyone gives different directions.",
            "critical_failure": "The helpers leave you holding it on the landing until dusk.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "standing": {"critical_success": {"neighbours": "+1"}, "success": {"neighbours": "+1"}},
        },
        {
            "label": "Just come for the pie",
            "description": "Plead a bad back.",
            "critical_success": "They know you're pretending, laugh, and feed you anyway until you can't move.",
            "success": "They give you a slice and get the postman to help.",
            "mild_success": "A small slice, and a look.",
            "mild_failure": "The pie is kept for people who carry furniture.",
            "failure": "They test your back by handing you a cat basket full of bricks.",
            "critical_failure": "They tell the whole town about your 'back'.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "conduct": "shifty",
        },
    ],
}
