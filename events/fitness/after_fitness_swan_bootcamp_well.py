# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_swan_bootcamp [fitness/swan_bootcamp.py]: bribe_it_with_bread on a win (in 2 to 8 days)
# --- End of story links ---

# Follows fitness_swan_bootcamp, when "bribe_it_with_bread" went well.

EVENT = {
    "id": "after_fitness_swan_bootcamp_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fitness_swan_bootcamp",
        "option": "bribe_it_with_bread",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "Your Price",
    "description": "You bought your way through the swan's bootcamp with bread, and word has got round. The other recruits want to know **your price**, and the sergeant has started looking at you as someone who brings bread often.",
    "options": [
        {
            "label": "Start a bread shop",
            "key": "set_up_as_quartermaster",
            "description": "Sell loaves to recruits at the park gate.",
            "critical_success": "You sell out by six every morning and the swan takes only a modest cut.",
            "success": "A brisk little trade. Everyone gets an easy session and you make a profit.",
            "mild_success": "You sell a few rolls and break even, plus a bit.",
            "mild_failure": "The swan takes most of the takings in crusts.",
            "failure": "You're stuck with a sack of old, hard rolls.",
            "critical_failure": "The swan finds you selling cheaper than its own bread seller and chases you round the bandstand, and the money you made blows away.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": 15},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Stop bribing and train",
            "description": "Show the sergeant you can do it for real.",
            "critical_success": "You finish every drill, and the swan places its own beret on your head for one solemn second.",
            "success": "You get through a full session and feel marvellous.",
            "mild_success": "You do most of it, wheezing.",
            "mild_failure": "The swan takes your effort as an insult to the arrangement.",
            "failure": "You collapse in a flower bed during star jumps.",
            "critical_failure": "The swan, deprived of bread, makes you do burpees until the park closes.",
            "effects": {"fitness": "+L"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Tell the others nothing",
            "description": "Deny everything and look at the sky.",
            "critical_success": "The swan admires your discretion and gives you the rest of the year off, certified.",
            "success": "Your secret is safe, and your training stays easy.",
            "mild_success": "They suspect, but can't prove it.",
            "mild_failure": "A recruit follows you to the bakery.",
            "failure": "Crumbs fall out of your sock during inspection.",
            "critical_failure": "A whole loaf drops out of your jumper and the entire squad turns on you.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "shifty",
        },
    ],
}
