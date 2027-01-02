# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_food_switch [pets_and_animals/food_switch.py]: cook_something_special on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows pet_food_switch, when "cook_something_special" went badly.

EVENT = {
    "id": "after_pet_food_switch",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "pet_food_switch",
        "option": "cook_something_special",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"pets": {"min": 1}},
    "title": "The Cats at the Window",
    "description": "Your home-cooked pet supper went badly wrong, but the smell of it travelled. A few days later there are **nine cats on your windowsill**, all waiting for service.",
    "options": [
        {
            "label": "Cook them a feast",
            "description": "Get it right this time",
            "critical_success": "Your second go is perfect. Their owners are so charmed that they pay you to cater.",
            "success": "Nine happy cats and a warm feeling.",
            "mild_success": "Eight are pleased. One sends it back.",
            "mild_failure": "They won't eat it, but they won't leave.",
            "failure": "Tomorrow there are fifteen.",
            "critical_failure": "They rush into the kitchen and everything that can break gets knocked to the floor.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Shoo them off",
            "description": "The kitchen is closed",
            "critical_success": "One firm clap and they file away. You find a dropped purse on the sill and hand it in for a reward.",
            "success": "Off they go.",
            "mild_success": "They go as far as the wall.",
            "mild_failure": "They move to the other window.",
            "failure": "You step out to shoo them and the door shuts behind you.",
            "critical_failure": "You chase them through the neighbour's bean plants.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_failure": {"neighbours": "-2"}},
        },
        {
            "label": "Take each one home",
            "description": "Find out where they live",
            "critical_success": "You meet half the street, and leave with tea, cake and an invitation to come back any time.",
            "success": "Nine doors, nine thank-yous.",
            "mild_success": "You take six home. Three just live 'around'.",
            "mild_failure": "One owner says you've been luring him.",
            "failure": "You deliver the wrong cat to the wrong house, twice.",
            "critical_failure": "You're scratched from wrist to elbow and accused of stealing cats.",
            "effects": {"social": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
            "checks": {"social": 1},
            "conduct": "honest",
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-2"},
            },
        },
    ],
}
