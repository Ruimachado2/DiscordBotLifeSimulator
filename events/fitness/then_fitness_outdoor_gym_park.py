# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_fitness_outdoor_gym_park [fitness/after_fitness_outdoor_gym_park.py]: bring_her_a_cake on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_fitness_outdoor_gym_park, when "bring_her_a_cake" went well.

EVENT = {
    "id": "then_fitness_outdoor_gym_park",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_fitness_outdoor_gym_park",
        "option": "bring_her_a_cake",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Recipe, Please",
    "description": "Your **cake at the outdoor gym** made her like you. The pensioner with the whistle has caught you by the park gate with a notebook and a sharp pencil. 'The recipe,' she says. 'I'm entering it in something.'",
    "options": [
        {
            "label": "Give her the recipe",
            "description": "Sharing is caring.",
            "critical_success": "She wins first prize, names you in her speech and hands you half the winnings.",
            "success": "She copies it out carefully and gives you a flask of tea for your trouble.",
            "mild_success": "She takes it, and suggests 'improvements' on the spot.",
            "mild_failure": "She can't read your writing and keeps you there until dusk while she works it out.",
            "failure": "Her cake does not rise and she says you left something out.",
            "critical_failure": "She enters it under your name, it comes last, and she blows the whistle at you in the street.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Bake it together",
            "description": "An afternoon in her kitchen.",
            "critical_success": "You learn her secret for never-soggy sponge and leave with two cakes and a new friend.",
            "success": "A floury, happy afternoon.",
            "mild_success": "The cake is good. The arm workout from the whisking is better.",
            "mild_failure": "She makes you hold the mixing bowl at arm's length, for form.",
            "failure": "You mix up the salt and the sugar and she blows the whistle indoors.",
            "critical_failure": "The oven is forgotten during a long story and the fire brigade knows her by name.",
            "effects": {"happiness": "+S", "intelligence": "+S", "fitness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Swap it for one of her secrets",
            "description": "She must have a few.",
            "critical_success": "She tells you how to sleep very deeply. It works, and you wake up feeling twenty years bouncier.",
            "success": "A fair swap: your sponge for her remedy for stiff knees.",
            "mild_success": "You get half a secret. The rest is for another day.",
            "mild_failure": "The secret is a very long story about a bus.",
            "failure": "She takes your recipe and remembers she has no secrets.",
            "critical_failure": "The secret is so shocking that you can't look anyone at the bowls club in the eye.",
            "effects": {"health": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
    ],
}
