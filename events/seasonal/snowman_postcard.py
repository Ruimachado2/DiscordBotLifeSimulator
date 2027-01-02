# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   season_festive_snow_globe [seasonal/festive_snow_globe.py]: befriend_the_tiny_snowman on a win (in 3 to 8 days)
# --- End of story links ---

# Days after leaving the snow globe: the tiny snowman keeps in touch.

EVENT = {
    "id": "season_festive_snowman_postcard",
    "once": True,
    "after": {
        "event": "season_festive_snow_globe",
        "option": "befriend_the_tiny_snowman",
        "outcome": "win",
        "in_days": [3, 8],
    },
    "title": "A Very Small Letter",
    "description": "A letter the size of a stamp is on your doormat, slightly damp. You need a magnifying glass. 'Dear friend from outside,' it says. 'Somebody has stopped shaking the globe. It has not snowed in days. Please advise.'",
    "options": [
        {
            "label": "Go and give it a shake",
            "description": "Find the stall. Do as he asks.",
            "critical_success": "You find the globe in a bargain box, buy it and shake it gently. It snows. The snowman weeps a little water and waves both sticks.",
            "success": "A good shake and the snow is back. Another tiny letter says thank you, in capitals.",
            "mild_success": "You shake a bit hard. He's fine, but he has complained.",
            "mild_failure": "You shake the wrong globe. A tiny London is furious.",
            "failure": "The stall holder thinks you're trying to steal it.",
            "critical_failure": "You drop it. You spend the evening rehousing a snowman in the freezer.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Write back with a magnifying glass",
            "description": "In very small handwriting.",
            "critical_success": "You become true pen friends. His letters arrive all winter, each with one perfect snowflake that never melts.",
            "success": "He writes back that your advice was sound and your handwriting enormous.",
            "mild_success": "Your reply arrives. It takes him a week to walk across it.",
            "mild_failure": "The ink runs and he thinks there's been a flood warning.",
            "failure": "You write too big. The letter flattens his tree.",
            "critical_failure": "You lick the envelope and there's a complaint of a giant tongue.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
        },
        {
            "label": "Sprinkle icing sugar through the letterbox",
            "description": "Send weather.",
            "critical_success": "It's the finest snow he's ever had. He makes a tiny snowman of it and names it after you.",
            "success": "He reports unusually sweet weather and no complaints.",
            "mild_success": "He reports sticky weather.",
            "mild_failure": "The postman has questions about the powder.",
            "failure": "It was flour. He's now a dumpling.",
            "critical_failure": "Ants.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Tell him it's thawing everywhere",
            "description": "Be honest.",
            "critical_success": "He takes it bravely and says that knowing you was worth every flake. Then it snows anyway, just for you, outside.",
            "success": "He thanks you for your honesty and takes up indoor hobbies.",
            "mild_success": "He sulks behind the plastic tree.",
            "mild_failure": "He asks to move in.",
            "failure": "His reply is a single, very cold dot.",
            "critical_failure": "He organises the other snow globes. They have demands.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M"},
        },
    ],
}
