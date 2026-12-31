# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   frozen_cat_again [frozen_town/cat_again.py]: any option except sit_with_it_a_while on a loss (in 2 days); sit_with_it_a_while (in 2 days)
# May book:
#   frozen_cat_again [frozen_town/cat_again.py]: any option except sit_with_it_a_while on a loss (in 2 days); sit_with_it_a_while (in 2 days), if its conditions hold
# --- End of story links ---

# The way home: find the cat again. A failed try comes round in two days.

HOME = {"place": "home", "flags": ["thawed_out", "-frozen_cat_fed", "-frozen_prints_found"]}
AGAIN = {"event": "frozen_cat_again", "in_days": 2}

EVENT = {
    "id": "frozen_cat_again",
    "title": "Stripes at the End of the Pier",
    "place": "frozen_town",
    "faction": None,
    "weight": 8,
    "conditions": {"days_away": {"min": 3}},
    "description": "At the very end of the pier, washing one paw, sits a white cat with blue stripes. Two of its eyes are shut. The third is watching you.",
    "options": [
        {
            "label": "Look it straight in the eyes",
            "description": "All three, if you can manage it.",
            "critical_success": "You don't blink. It does. You wake on the pavement, rested, with a blue whisker in your pocket.",
            "success": "You faint on purpose, more or less, and wake on the pavement at home with a blue whisker in your pocket.",
            "mild_success": "You blink, but it takes pity. You wake on the pavement at home, one blue whisker in your pocket.",
            "mild_failure": "You blink first. It goes back to washing.",
            "failure": "You go cross-eyed. It yawns and strolls off.",
            "critical_failure": "You stare so hard your eyelashes freeze together.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": HOME,
            "failure_followup": AGAIN,
        },
        {
            "label": "Chase it",
            "description": "Grab first, think later.",
            "critical_success": "You catch it in a perfect dive, and you both land on the warm pavement at home. It leaves you a whisker.",
            "success": "You get one hand on its tail and the world tips. Home, with a whisker.",
            "mild_success": "You trip over it and fall all the way home. There's a whisker on your sleeve.",
            "mild_failure": "It isn't where your hands are.",
            "failure": "You slide off the end of the pier onto the frozen sea.",
            "critical_failure": "You slide so far out that it's a very long walk back.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-M"},
            "sets": HOME,
            "failure_followup": AGAIN,
        },
        {
            "label": "Remind it about the sandwich",
            "description": "It owes you, a bit.",
            "conditions": {"flags": ["frozen_cat_fed"]},
            "critical_success": "It remembers fondly. You're home before you finish the sentence, whisker and all.",
            "success": "It considers, then bumps your ankle. You wake at home with a blue whisker in your pocket.",
            "mild_success": "It expected another one, but it lets you off. Home, with a whisker.",
            "mild_failure": "It asks, with its eyes, where today's is.",
            "failure": "It remembers the sandwich differently.",
            "critical_failure": "It remembers there was pickle. It hasn't forgiven the pickle.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": HOME,
            "failure_followup": AGAIN,
        },
        {
            "label": "Set the warm pebble down",
            "description": "No cat can resist a warm stone.",
            "conditions": {"flags": ["forever_warm_pebble"]},
            "critical_success": "It curls round it, purring, and the thaw carries you gently home. The pebble's back in your pocket, with a whisker.",
            "success": "It settles on the pebble. You doze beside it and wake at home, pebble and whisker in your pocket.",
            "mild_success": "It takes a while, but you both nod off. You wake at home with the pebble and a whisker.",
            "mild_failure": "It sniffs the pebble and isn't impressed.",
            "failure": "It bats the pebble off the pier and you spend the day fetching it.",
            "critical_failure": "It sits on the pebble and won't give it back until the day after tomorrow.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"health": "-S"},
            "sets": HOME,
            "failure_followup": AGAIN,
        },
        {
            "label": "Sit with it a while",
            "description": "There's no hurry. There's no time.",
            "critical_success": "You watch the stopped sea together. Nothing has ever been so calm.",
            "success": "A long, peaceful sit.",
            "mild_success": "It tolerates you.",
            "mild_failure": "Your bottom freezes to the bench.",
            "failure": "You catch a chill, and it moves away from your sneezing.",
            "critical_failure": "You're stuck to the bench until the next day, which doesn't come.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L"},
            "failure_effects": {"health": "-S"},
            "followup": AGAIN,
            "failure_followup": AGAIN,
        },
    ],
}
