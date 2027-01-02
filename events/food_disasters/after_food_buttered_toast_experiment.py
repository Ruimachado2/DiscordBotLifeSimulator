# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_buttered_toast_experiment [food_disasters/buttered_toast_experiment.py]: call_it_a_science_experiment on a win (in 2 to 8 days)
# May book:
#   then_food_buttered_toast_experiment [food_disasters/then_food_buttered_toast_experiment.py]: present_your_findings on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows food_buttered_toast_experiment, when "call_it_a_science_experiment" went well.

EVENT = {
    "id": "after_food_buttered_toast_experiment",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_buttered_toast_experiment",
        "option": "call_it_a_science_experiment",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Toast Conference",
    "description": "Your **toast research** has been noticed. You are invited to the Little Bracing Symposium on Breakfast Physics, held in a church hall. A rival professor will be there, with a crumpet.",
    "options": [
        {
            "label": "Present your findings",
            "description": "To the whole hall.",
            "critical_success": "You get a standing ovation and a small cash prize. The crumpet professor weeps.",
            "success": "Your talk goes down well and the questions are kind.",
            "mild_success": "You get polite applause and one very long question.",
            "mild_failure": "Your slides are in the wrong order and end with breakfast.",
            "failure": "You drop your demonstration slice. It lands butter side up, ruining everything.",
            "critical_failure": "The toast will not fall at all. It circles the hall, and you are asked to leave with it.",
            "effects": {"intelligence": "+M", "social": "+S", "stress": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Debate the crumpet professor",
            "description": "Settle it in public.",
            "critical_success": "You win so kindly that the professor asks to be your assistant.",
            "success": "A spirited debate, and most of the hall sides with toast.",
            "mild_success": "A draw, followed by shared refreshments.",
            "mild_failure": "The professor has charts. So many charts.",
            "failure": "You call a crumpet 'basically toast' and the whole room turns against you.",
            "critical_failure": "It ends in a butter fight and you are billed for the hall curtains.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Just enjoy the free buffet",
            "description": "Science can wait.",
            "critical_success": "The buffet is magnificent and nobody asks you a single question.",
            "success": "A very good plate of things on toast.",
            "mild_success": "Mostly crusts left, but nice ones.",
            "mild_failure": "Someone recognises you and asks for your data between mouthfuls.",
            "failure": "The buffet was an experiment. You were not told which bit.",
            "critical_failure": "You eat the rival's exhibit. It was three weeks old and had been on the floor twice.",
            "effects": {"happiness": "+M", "health": "+XS"},
            "failure_effects": {"health": -15},
        },
    ],
}
