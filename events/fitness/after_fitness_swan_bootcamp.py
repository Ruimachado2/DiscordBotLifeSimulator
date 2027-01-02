# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_swan_bootcamp [fitness/swan_bootcamp.py]: bribe_it_with_bread on a loss (in 2 to 8 days)
# May book:
#   then_fitness_swan_bootcamp [fitness/then_fitness_swan_bootcamp.py]: plead_your_case on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows fitness_swan_bootcamp, when "bribe_it_with_bread" went badly.

EVENT = {
    "id": "after_fitness_swan_bootcamp",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fitness_swan_bootcamp",
        "option": "bribe_it_with_bread",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "Court Martial in the Park",
    "description": "Your attempt to **bribe Sergeant Swan with bread** did not end well. A duck has delivered a summons. You are to appear at the bandstand at 6am, in shorts.",
    "options": [
        {
            "label": "Do the punishment drills",
            "description": "Take it like a recruit.",
            "critical_success": "You do the drills so well that the swan places its own beret on your head for a moment.",
            "success": "A tough morning, and your record is wiped.",
            "mild_success": "You finish, eventually. The swan hisses in a neutral way.",
            "mild_failure": "You are made to start again from one.",
            "failure": "You fall in the pond during the star jumps.",
            "critical_failure": "The swan adds a week of dawn drills and stands outside to make sure.",
            "effects": {"fitness": "+M"},
            "failure_effects": {"health": -15},
            "checks": {"fitness": 1},
        },
        {
            "label": "Plead your case",
            "description": "It was only a crust.",
            "critical_success": "Your defence is so fine that the ducks carry you round the bandstand.",
            "success": "The charge is dropped because there are no crumbs to prove it.",
            "mild_success": "You get off with a warning and one press-up.",
            "mild_failure": "The only witness is a duck, and it is not on your side.",
            "failure": "A forgotten crust falls from your pocket in the middle of your speech.",
            "critical_failure": "You are bitten for being rude to the bandstand court.",
            "effects": {"intelligence": "+S", "social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Do not attend",
            "description": "What can a swan do?",
            "critical_success": "It can do nothing at all. You sleep until nine, gloriously.",
            "success": "You have a lovely lie-in and hear no more about it.",
            "mild_success": "A duck leaves a stiff note.",
            "mild_failure": "The duck returns every hour with a new note.",
            "failure": "Three geese walk you to the bandstand anyway.",
            "critical_failure": "A swan is standing on your doorstep at 6am, and it has all week.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"failure": {"geese": "-1"}},
        },
    ],
}
