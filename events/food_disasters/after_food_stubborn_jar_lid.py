# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_stubborn_jar_lid [food_disasters/stubborn_jar_lid.py]: ask_a_stronger_person_to_help on a win (in 2 to 8 days)
# May book:
#   then_food_stubborn_jar_lid [food_disasters/then_food_stubborn_jar_lid.py]: put_up_the_deckchair on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows food_stubborn_jar_lid, when "ask_a_stronger_person_to_help" went well.

EVENT = {
    "id": "after_food_stubborn_jar_lid",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_stubborn_jar_lid",
        "option": "ask_a_stronger_person_to_help",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Your Turn to Help",
    "description": "Somebody kindly **opened your jar of pickled onions** for you. Now they are back, holding something of their own, looking hopeful. 'You owe me one,' they say. 'It's a deckchair.'",
    "options": [
        {
            "label": "Put up the deckchair",
            "description": "How hard can it be?",
            "critical_success": "It clicks up first time. You share it, two cold drinks and a new friendship.",
            "success": "A short struggle and a proper chair. Favour repaid.",
            "mild_success": "It is chair-shaped. They sit with caution.",
            "mild_failure": "You trap your own fingers, twice.",
            "failure": "It folds up with both of you in it.",
            "critical_failure": "You snap a piece of wood clean off and owe them a new chair.",
            "effects": {"social": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-S"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Offer onions instead",
            "description": "Pay in pickle.",
            "critical_success": "They love the onions so much that they say you are even for life.",
            "success": "A fair swap, enjoyed on the step.",
            "mild_success": "They take the onions and still ask about the chair.",
            "mild_failure": "They have gone off onions.",
            "failure": "You drop the jar and it does not need opening any more.",
            "critical_failure": "The onions disagree with them badly and you are blamed all the way down the street.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Find someone stronger still",
            "description": "Pass the favour along.",
            "critical_success": "You start a chain of favours that ends with the whole street having a picnic.",
            "success": "A passing stranger opens the chair with one hand. Everyone is happy.",
            "mild_success": "You find someone, after a long search.",
            "mild_failure": "The stronger person wants a favour too. It is a bigger one.",
            "failure": "Now you owe two people.",
            "critical_failure": "The helpers fall out over technique and the deckchair ends up in a tree.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
    ],
}
