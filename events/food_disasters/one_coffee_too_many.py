# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   food_coffee_master_plan [food_disasters/coffee_master_plan.py]: plan_your_whole_life on a win (next day)
#   food_coffee_parcels [food_disasters/coffee_parcels.py]: have_a_twelfth_for_science on a loss (next day)
# --- End of story links ---

# Eleven free refills. Failing the twelfth books coffee_parcels;
# planning your life books coffee_master_plan.

EVENT = {
    "id": "food_one_coffee_too_many",
    "title": "One Coffee Too Many",
    "description": "The new café on the corner does free refills, and you were reading something interesting. The waitress says that was your eleventh. Your left eyelid is tapping out a message, and you can hear the biscuits.",
    "options": [
        {
            "label": "Walk it off",
            "description": "A nice calm stroll. Just a little one.",
            "critical_success": "You stroll home at a gentle sprint, feeling marvellous. On the way you find a twenty pound note, a lost tortoise and inner peace.",
            "success": "Three brisk laps of the park and you're yourself again, only fitter.",
            "mild_success": "It works, mostly. You're calm by teatime, apart from one knee that keeps going.",
            "mild_failure": "You walk until the coffee wears off, which turns out to be two villages away. The bus home takes ages.",
            "failure": "You overtake a milk float, a cyclist and your own good sense. You wake up on a bench with one shoe.",
            "critical_failure": "You walk so fast that you can't stop, and go straight through the duck pond and out the other side. The ducks will not forget.",
            "checks": {"health": 1},
            "effects": {"fitness": "+M", "stress": "-S"},
            "money_lost": {"mild_failure": "-XS", "failure": "-XS"},
            "failure_sets": {"flags": ["mood_soggy"]},
        },
        {
            "label": "Clean the entire house",
            "description": "Use this power for good.",
            "critical_success": "Every surface gleams. You find the remote, your old school tie and a room you didn't know you had.",
            "success": "The house has never looked so good. You alphabetise the spices for the joy of it.",
            "mild_success": "You do a brilliant job of exactly half of every room.",
            "mild_failure": "You scrub one patch of the bath for two hours. It is a very clean patch.",
            "failure": "You polish the floor until nobody can stand up on it, including you. Something expensive goes over.",
            "critical_failure": "You clean so hard that the pattern comes off the plates, the paint off the door and the fur off a neighbour's cat. You pay for all three.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
            "sets": {"flags": ["mood_wired"]},
            "failure_sets": {"flags": ["mood_wired"]},
        },
        {
            "label": "Have a twelfth. For science",
            "description": "Somebody has to find out what happens.",
            "critical_success": "Time stops. You read every book in the café, learn the oboe and get back to your seat before the spoon hits the floor.",
            "success": "The world goes slow and clear. You finish the crossword, the waitress's tax return and a theory about pigeons.",
            "mild_success": "You have one very clever thought. You lose it, but you remember it was good.",
            "mild_failure": "You talk for forty minutes without breathing in. The café slowly empties.",
            "failure": "You agree to things. You don't know which things. The waitress is holding a clipboard.",
            "critical_failure": "You begin to vibrate, then hum, then sink gently through the café floor. They put a rug over the hole.",
            "difficulty": "hard",
            "checks": {"health": 1},
            "effects": {"intelligence": "+L", "happiness": "+S"},
            "failure_effects": {"health": "-M", "stress": "+M"},
            "sets": {"flags": ["mood_wired"]},
            "failure_sets": {"flags": ["mood_wired"]},
            "failure_followup": {"event": "food_coffee_parcels", "in_days": 1},
            "deadly": "Vibrated through the floor after a twelfth coffee",
        },
        {
            "label": "Plan your whole life",
            "description": "Borrow a pen. And the napkins.",
            "critical_success": "Four hundred napkins later, you have a plan so good that the café frames the first one.",
            "success": "You map out the next forty years, with diagrams. It all makes perfect sense.",
            "mild_success": "You plan your life as far as next Thursday. It's a solid Thursday.",
            "mild_failure": "The plan is mostly arrows. They all point at the word SOUP.",
            "failure": "You write the same sentence on every napkin, smaller each time, and are asked to leave.",
            "critical_failure": "You present your plan to the whole café, standing on a table. The table has other plans.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["mood_wired"]},
            "followup": {"event": "food_coffee_master_plan", "in_days": 1},
        },
    ],
}
