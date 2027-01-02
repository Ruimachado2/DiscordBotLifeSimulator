# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_freak_cheese_wheel_avalanche [freak_accidents/after_freak_cheese_wheel_avalanche.py]: help_the_cheese_man on a loss (in 2 to 8 days)
#   after_freak_cheese_wheel_avalanche_well [freak_accidents/after_freak_cheese_wheel_avalanche_well.py]: help_the_cheese_man on a win (in 2 to 8 days)
# --- End of story links ---

# A farmers' market cheese stall collapses on a slope.

EVENT = {
    "id": "freak_cheese_wheel_avalanche",
    "title": "Cheese Avalanche",
    "description": (
        "The farmers' market is on a slope this year. Nobody told the cheese man. His stall "
        "gives a creak, then a crack, and then forty giant wheels of extremely mature cheddar "
        "are rolling down the high street, gathering speed and smell.\n\n"
        "{name} is at the bottom of the high street, buying a pasty."
    ),
    "options": [
        {
            "label": "Catch a wheel",
            "description": "Free cheese for anyone brave enough.",
            "critical_success": "You catch a wheel in a perfect rugby tackle. The cheese man lets you keep it. You eat cheddar for a month.",
            "success": "You catch one, and the cheese man gives you a wedge for your trouble.",
            "mild_success": "You catch a small one. It's still enormous. Your arms are sore.",
            "mild_failure": "The wheel bowls you over like a skittle and keeps going.",
            "failure": "Three wheels hit you in a row. You smell of cheddar and regret.",
            "critical_failure": "It's a wheel of the very hard cheese. The extra-mature one. The heavy one.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"health": -30},
            "deadly": "Flattened by a giant round cheese on wheels",
        },
        {
            "label": "Hurdle them",
            "description": "Jump each wheel as it comes. Like a video game, but cheesier.",
            "critical_success": "You jump over every single wheel while people clap wildly. Someone shouts 'Olympics!'",
            "success": "You clear most of them and dodge the rest. The pasty survives too.",
            "mild_success": "You clear a few and roll out of the way of the rest.",
            "mild_failure": "You clear one, then land on another and ride it into a bin.",
            "failure": "You jump straight into the path of the biggest one.",
            "critical_failure": "You jump, and the cheese jumps with you.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "fitness": "+S"},
            "failure_effects": {"health": -25},
            "deadly": "Mistimed a jump over a runaway cheese",
        },
        {
            "label": "Duck into a shop doorway",
            "description": "Let the dairy pass.",
            "critical_success": "You duck into a bakery just in time. The baker is so relieved for you that you get a free cake.",
            "success": "You shelter in a doorway and watch the cheese go by. Majestic, really.",
            "mild_success": "You shelter, but a wheel bounces off the door frame and gives you a fright.",
            "mild_failure": "The door is locked. A wheel clips your hip on the way past.",
            "failure": "The doorway was a cheese shop. The cheese is coming home.",
            "critical_failure": "A wheel follows you into the doorway and pins you there for an hour.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Help the cheese man",
            "conduct": "kind",
            "description": "Run up the hill, against the cheese.",
            "critical_success": "You and the cheese man save the last three wheels. He names a cheese after you.",
            "success": "You help him chase down a few wheels. He's ever so grateful and slips you a voucher.",
            "mild_success": "You save one wheel. He hugs you. It's a strong hug and he smells of cheese.",
            "mild_failure": "You save nothing, but you get a lot of thanks for trying.",
            "failure": "You trip and bring down the honey stall as well. You're not popular.",
            "critical_failure": "The cheese man thinks you tipped the stall over. So does the local paper. You pay for every wheel you didn't touch.",
            "critical_failure_effects": {"social": -30},
            "money_lost": {"critical_failure": -80},
            "checks": {"social": 1, "fitness": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": 15},
            "money_gained": {"success": "+S"},
        },
        {
            "label": "Whistle for the chads",
            "description": "Big lads. Soft hands. They'll know what to do.",
            "conditions": {"flags": ["item_gym"], "rep": {"gym_chads": {"min": 2}}},
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+L"},
            "failure_effects": {"happiness": "-S"},
            "critical_failure": "The chads arrive, see the cheese and think it's a new event. It gets much faster.",
            "failure": "Winston catches the first wheel, names it, and won't give it back. The rest carry on.",
            "mild_failure": "Only Desmond hears you. He saves one wheel and is very proud of it.",
            "mild_success": "The chads catch about half, calling each one 'champ'.",
            "success": "A wall of vests steps into the road and catches every wheel like a baby. The cheese man weeps, and so does Winston.",
            "critical_success": "Forty wheels, forty catches, and a lap of honour down the high street with you on Bernadette's shoulders.",
        },
    ],
}
