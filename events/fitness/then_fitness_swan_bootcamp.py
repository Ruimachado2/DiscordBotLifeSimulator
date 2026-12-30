# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_fitness_swan_bootcamp [fitness/after_fitness_swan_bootcamp.py]: plead_your_case on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_fitness_swan_bootcamp, when "plead_your_case" went badly.

EVENT = {
    "id": "then_fitness_swan_bootcamp",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_fitness_swan_bootcamp",
        "option": "plead_your_case",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "Sentencing at the Bandstand",
    "description": "Your **defence before the bandstand court** did not go your way. A duck now waddles up with your sentence written on a lolly stick. You may pick one of three.",
    "options": [
        {
            "label": "Three days of bread duty",
            "description": "Carry the loaf for Sergeant Swan.",
            "critical_success": "You carry it so smartly that the swan pardons you in full and salutes.",
            "success": "Three days of crusts, done well. You're a free recruit.",
            "mild_success": "You manage it, though one slice goes missing and questions are asked.",
            "mild_failure": "The loaf is heavier than it sounds and the ducks mob you.",
            "failure": "You drop it in the pond and start again.",
            "critical_failure": "You eat a slice without thinking. The sentence is doubled and so is the hissing.",
            "effects": {"happiness": "+S", "fitness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
        {
            "label": "Run ten laps of the pond",
            "description": "Get it over in one go.",
            "critical_success": "You finish so fast that the ducks can't count you, and everyone calls it twenty.",
            "success": "Ten honest laps. The record is clean.",
            "mild_success": "You manage ten, the last two at a stroll.",
            "mild_failure": "The ducks dispute your count and make it twelve.",
            "failure": "You slip on something a duck left and finish limping.",
            "critical_failure": "The swan runs behind you the whole way, and it does not tire.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Appeal to a higher bird",
            "description": "Surely somebody outranks a swan.",
            "critical_success": "A passing heron overturns the whole case with one long stare.",
            "success": "The appeal is heard and the sentence is halved, then forgotten.",
            "mild_success": "Your appeal is noted. It buys you a week.",
            "mild_failure": "There is a form, and only a duck can stamp it.",
            "failure": "The higher bird turns out to be the swan's friend.",
            "critical_failure": "Every bird in the park sits on the appeal and you get all three sentences.",
            "effects": {"stress": "-S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
    ],
}
