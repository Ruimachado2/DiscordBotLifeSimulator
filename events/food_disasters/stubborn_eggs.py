# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_food_stubborn_eggs [food_disasters/after_food_stubborn_eggs.py]: make_egg_mayonnaise on a loss (in 2 to 8 days)
# --- End of story links ---

# The Eggs That Will Not Peel

EVENT = {
    "id": "food_stubborn_eggs",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Eggs That Will Not Peel",
    "description": (
        "You boiled six eggs for a picnic. They are cooked. They look fine. "
        "They also cling to their shells like limpets, and every one you "
        "peel comes away in little white chunks.\n\n"
        "You now have six pitted moons on a plate, and the picnic is in an "
        "hour."
    ),
    "options": [
        {
            "label": "Keep peeling",
            "description": "Slow and steady. Tiny fingernails.",
            "critical_success": "You hit a rhythm. The last three come out in one perfect piece each, and you feel like a master craftsperson.",
            "success": "You work through them patiently. Four are lovely and two are a bit rough, and nobody minds at all.",
            "mild_success": "You get them done, though they look like they've been in a minor accident. Fine with salt.",
            "mild_failure": "You lose most of the egg to the shell. What's left would fit in a thimble.",
            "failure": "You peel so hard that an egg shoots out of your hand and across the kitchen. Next door's cat, who has been waiting for this, takes it.",
            "critical_failure": "One of the eggs wasn't fully cooked and sprays the front of your shirt. The picnic is now at risk, as is the shirt.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"stress": "+XS", "happiness": "+S"},
        },
        {
            "label": "Tap them with a spoon",
            "description": "A trick you saw once.",
            "critical_success": "The shell slides off in a single satisfying piece. You do it five more times, like a magician.",
            "success": "The spoon trick works, mostly. You get a good set of eggs and a faint sense of smugness.",
            "mild_success": "Half the eggs come out clean. The other half are 'rustic'.",
            "mild_failure": "The spoon cracks one egg in two. You eat that one yourself, standing up.",
            "failure": "You hit one too hard and break the spoon. The egg is fine. The spoon is a loss.",
            "critical_failure": "The spoon goes through the egg and the bowl, and your thumb takes a small knock. You use a lot of plasters.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "health": "-XS"},
        },
        {
            "label": "Make egg mayonnaise",
            "description": "Nobody can tell a ragged egg when it's been mashed.",
            "critical_success": "The egg mayonnaise is the best you've ever made. People ask for a second sandwich and a third.",
            "success": "You mash everything up with mayo and chives. Perfectly good sandwiches, no one the wiser.",
            "mild_success": "The filling is a bit lumpy with shell. A crunch here and there passes for 'texture'.",
            "mild_failure": "You run out of mayonnaise and have to use salad cream. It's an odd taste but not a crime.",
            "failure": "A piece of shell sits in every sandwich. People bite down and look round the table in slow horror.",
            "critical_failure": "You forget the bread. The picnic turns into six people with a tub of egg and spoons.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "money": "-XS"},
        },
        {
            "label": "Buy ready-peeled eggs",
            "description": "They exist. They are in a bag.",
            "critical_success": "The shop has a multipack on offer and you also find a very good scotch egg. You are the star of the picnic.",
            "success": "The shop eggs are perfect, smooth and shiny, almost suspiciously so. Nobody argues.",
            "mild_success": "They are fine, though they smell faintly of the packet. A bit of salt helps.",
            "mild_failure": "The shop is out of eggs. You buy crisps and tell everyone it is a theme.",
            "failure": "The eggs are good, but you've missed the start of the picnic and sit alone at the end of the blanket.",
            "critical_failure": "You buy the eggs and leave them in the shop. You have six peeled eggs of your own at home and a very long walk.",
            "checks": {"social": 1},
            "effects": {"money": "-S", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "food_village_bake_off"}]},
                    "success": "Dorothy sells them at the post office. 'Can't peel an egg?' she says, delighted. They're perfect.",
                    "failure": "Dorothy, at the post office, takes a very long time finding your change. You miss the start of the picnic.",
                },
            ],
        },
    ],
}
