# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_food_stubborn_jar_lid [food_disasters/after_food_stubborn_jar_lid.py]: ask_a_stronger_person_to_help on a win (in 2 to 8 days)
#   after_food_stubborn_jar_lid_badly [food_disasters/after_food_stubborn_jar_lid_badly.py]: ask_a_stronger_person_to_help on a loss (in 2 to 8 days)
# --- End of story links ---

# The Jar That Will Not Open

EVENT = {
    "id": "food_stubborn_jar_lid",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Jar That Will Not Open",
    "description": (
        "A jar of pickled onions sits on the counter, lid on tight. You "
        "have tried a tea towel, a rubber glove and a firm, loud word. "
        "Nothing.\n\n"
        "It has been twenty minutes. The jar is, as far as you can tell, "
        "winning."
    ),
    "options": [
        {
            "label": "Run it under hot water",
            "description": "Science, apparently.",
            "critical_success": "The lid pops with a satisfying hiss. The onions are perfect and you feel like a scientist, a champion and a genius.",
            "success": "A minute under the hot tap and the lid gives. The onions taste of victory.",
            "mild_success": "It opens, but only after a second go and a lot of grunting.",
            "mild_failure": "The glass gets hot, the lid does not. You burn your fingers on the jar.",
            "failure": "You run the tap so long the hot water runs out. The jar is still shut.",
            "critical_failure": "The jar slips, hits the sink and cracks. You now own a jar of onions and a small flood.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Strike it with a spoon",
            "description": "Tap the lid. Break the seal.",
            "critical_success": "One clean tap and the lid sighs open. You raise the spoon like a sword and eat an onion in triumph.",
            "success": "The seal breaks with a pop. You nod at the spoon with new respect.",
            "mild_success": "It takes six taps and a dent in the lid, but it opens.",
            "mild_failure": "You dent the spoon and not the lid. The jar stays smug.",
            "failure": "The spoon bounces off and hits the window. Something outside yelps.",
            "critical_failure": "You hit the jar too hard. The lid pings off the wall, the kettle and the ceiling, then finds you right between the eyes. The onions outlive you.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-S", "health": "-XS"},
            "deadly": "Struck down by a flying jam-jar lid",
        },
        {
            "label": "Ask a stronger person to help",
            "description": "It's nothing to be ashamed of. Well, a bit.",
            "critical_success": "The helper opens it with one finger. They are modest, you share the onions and you have a lovely chat.",
            "success": "A flex, a twist and it's open. A good afternoon with a stranger.",
            "mild_success": "They take a couple of attempts, then it opens. Their pride is slightly hurt.",
            "mild_failure": "They can't open it either. You have two people and a jar.",
            "failure": "They open it, with a smirk. You are never quite allowed to forget.",
            "critical_failure": "They open it so hard the onions fly across the room. You find one in the fruit bowl three days later.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Give up and have cheese",
            "description": "Cheese has no lids.",
            "critical_success": "The cheese is excellent. You eat it with crackers and feel a lovely calm. The jar can wait for another day.",
            "success": "A cheddar sandwich, as good as any onion. You smile.",
            "mild_success": "Cheese is fine. It's not onions, but it's fine.",
            "mild_failure": "You have no crackers. The cheese goes down alone.",
            "failure": "The cheese is gone, the onions are not. You think about the jar all night.",
            "critical_failure": "The cheese is off. You feel a bit ill and the jar sits on the counter, grinning.",
            "checks": {"health": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Hand it to {hench}",
            "description": "This is what staff are for.",
            "conditions": {"flags": ["has_henchperson"]},
            "critical_success": "{hench} opens it with two fingers, then every jar in the house, and says it was an honour. Onions for all.",
            "success": "{hench} opens it without a word and fans you while you eat.",
            "mild_success": "{hench} gets it open and takes three onions as a fee.",
            "mild_failure": "{hench} says it isn't in the job description.",
            "failure": "{hench} drops it on your foot.",
            "critical_failure": "{hench} smashes the jar with a mallet and calls it open.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["hench_loyalty_up"]},
            "failure_sets": {"flags": ["hench_loyalty_down"]},
        },
    ],
}
