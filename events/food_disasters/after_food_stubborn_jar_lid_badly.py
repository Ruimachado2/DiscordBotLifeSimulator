# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_stubborn_jar_lid [food_disasters/stubborn_jar_lid.py]: ask_a_stronger_person_to_help on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows food_stubborn_jar_lid, when "ask_a_stronger_person_to_help" went badly.

EVENT = {
    "id": "after_food_stubborn_jar_lid_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_stubborn_jar_lid",
        "option": "ask_a_stronger_person_to_help",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Never Ask Again",
    "description": "Asking someone else to open that jar did your pride no favours. Now a new jar, holding your very favourite thing, is sitting there with its lid on tight, and you have sworn **you will open this one alone**.",
    "options": [
        {
            "label": "Train your grip",
            "description": "A week of squeezing tennis balls first.",
            "critical_success": "The lid spins off with one finger. You could open anything, and people know it.",
            "success": "A firm twist and a happy pop.",
            "mild_success": "It opens on the fourth go, and you call that a win.",
            "mild_failure": "Your hand is too tired to hold a spoon.",
            "failure": "You strain your thumb.",
            "critical_failure": "You squeeze so hard you break the jar and need to buy another.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Use cunning",
            "description": "Hot water, a butter knife and a theory.",
            "critical_success": "One tap in exactly the right spot and off it comes, to applause from nobody, which is perfect.",
            "success": "The hot water trick works like a charm.",
            "mild_success": "It opens, though the label is soup now.",
            "mild_failure": "You scald your fingers and the lid holds.",
            "failure": "The knife slips and there's a plaster involved.",
            "critical_failure": "The glass cracks and your favourite thing goes down the sink.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
            "critical_failure_effects": {"happiness": -25},
        },
        {
            "label": "Admit defeat quietly",
            "description": "Eat something else and tell no one.",
            "critical_success": "You find an even nicer snack behind it, with some forgotten money.",
            "success": "Toast is lovely, actually.",
            "mild_success": "You're content enough, mostly.",
            "mild_failure": "You keep glancing at the jar.",
            "failure": "The jar is still there at midnight and so are you.",
            "critical_failure": "Someone walks in, opens it with one hand and asks what all the fuss was.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}
