# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_food_stubborn_jar_lid [food_disasters/after_food_stubborn_jar_lid.py]: put_up_the_deckchair on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_food_stubborn_jar_lid, when "put_up_the_deckchair" went badly.

EVENT = {
    "id": "then_food_stubborn_jar_lid",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_food_stubborn_jar_lid",
        "option": "put_up_the_deckchair",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Physiotherapy for a Deckchair",
    "description": "Your **battle with their deckchair** ended badly for all concerned. They have not given up on you. A card has come through the door: 'There's a class. We could go together. It's called Understanding Folding.'",
    "options": [
        {
            "label": "Go to the class",
            "description": "Learn the frame properly.",
            "critical_success": "You are a natural. By teatime you can put up six chairs with your eyes shut, and they are very proud.",
            "success": "Three chairs up, no injuries. A fine morning.",
            "mild_success": "You get the hang of one hinge.",
            "mild_failure": "Your chair comes out as a sort of easel.",
            "failure": "You fold the teacher's chair with the teacher in it.",
            "critical_failure": "You catch your thumb so badly that it needs a bag of peas all evening.",
            "effects": {"intelligence": "+M", "social": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Buy them a chair that doesn't fold",
            "description": "Solve it with money.",
            "critical_success": "It's so comfortable that they weep and insist on splitting the cost.",
            "success": "A solid chair. The matter is closed for good.",
            "mild_success": "It's fine, though they say it lacks character.",
            "mild_failure": "It won't fit through their gate.",
            "failure": "It's far too low and they can't get out of it.",
            "critical_failure": "It folds. Nobody knows how. You pay for it and for their back rub.",
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-S",
            },
        },
        {
            "label": "Sit on the grass",
            "description": "Who needs chairs?",
            "critical_success": "You picnic on a rug, and it's so pleasant that they give the deckchair to a charity shop.",
            "success": "A lovely lazy hour with no hinges anywhere.",
            "mild_success": "Nice, until the damp comes through.",
            "mild_failure": "They cannot get up again without a great deal of help.",
            "failure": "You sit on something a dog left.",
            "critical_failure": "Ants. Very many ants, and each one is your fault.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
    ],
}
