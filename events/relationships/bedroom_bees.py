# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   rel_first_honey [relationships/first_honey.py]: move_the_hive_to_the_garden on a win (in 4 to 8 days), if its conditions hold
# --- End of story links ---

# Bees in the Bedroom

EVENT = {
    "id": "rel_bedroom_bees",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": ["dating", "married"]},
    "title": "Bees in the Bedroom",
    "description": (
        "{partner} has taken up beekeeping. They have decided the best "
        "place for the hive is the wardrobe, 'for the warmth'.\n\n"
        "There are now twenty thousand bees in your bedroom. One of them "
        "is sitting on your pillow, looking at you as if you're the one "
        "who moved in."
    ),
    "options": [
        {
            "label": "Learn to love the bees",
            "description": "Get a little hat. Name the queen.",
            "critical_success": "The bees adore you. They make honey that wins a prize at the county show. {partner} says you're the best bee parent there is.",
            "success": "You and the bees reach an understanding. The honey is gorgeous and {partner} is delighted.",
            "mild_success": "The bees tolerate you. You get a jar of honey and only four stings.",
            "mild_failure": "The bees tolerate {partner}. They do not tolerate you. You sleep in the bath.",
            "failure": "The bees take your side of the bed. They're very firm about it.",
            "critical_failure": "The queen bee takes a dislike to you. The whole hive follows you to work.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "hair_beard_of_bees",
                                "option": "volunteer_your_head",
                                "outcome": "failure",
                            }
                        ]
                    },
                    "failure": "The bees have heard about you from the duck pond. They take your side of the bed.",
                },
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "The queen bee takes a dislike to you. The whole hive follows you everywhere.",
                },
            ],
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"happiness": "+M", "health": "+S", "money": "+S"},
            "failure_effects": {"health": -15, "stress": "+M"},
        },
        {
            "label": "Become the bee king",
            "description": "Stand among them. Let them crown you.",
            "critical_success": "Twenty thousand bees form a crown on your head. {partner} weeps at the beauty of it. The local paper calls you the Bee Monarch.",
            "success": "The bees crown you and hum your name. {partner} is very impressed. The neighbours are very frightened.",
            "mild_success": "Some of the bees crown you. The rest go for {partner}. It's a partial coronation.",
            "mild_failure": "The bees build a crown, then change their minds and sting you through it.",
            "failure": "The bees turn against you. You spend the night in hospital, swollen up like a beach ball.",
            "critical_failure": "You were crowned by bees, then the bees had second thoughts.",
            "checks": {"health": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -30},
            "standing": {"success": {"neighbours": "-1"}},
            "deadly": "Crowned by bees, then stung by them",
        },
        {
            "label": "Move the hive to the garden",
            "description": "Carefully. Very carefully.",
            "critical_success": "You move the hive in one smooth go. The bees love the garden and pollinate your sad tomatoes into prize winners.",
            "success": "The hive is in the garden. {partner} visits every morning in a dressing gown. Peace returns.",
            "mild_success": "Most of the bees move. A loyal few stay in the wardrobe. You've given them a sock each.",
            "mild_failure": "You drop the hive on the stairs. The bees take the stairs. You escape down the drainpipe.",
            "failure": "The bees follow you to work instead. They have opinions about your job.",
            "critical_failure": "The bees move into next door's house. Next door are now beekeepers, and furious.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "failure": "The bees move into your coat instead. You take them to the shops. They have opinions.",
                }
            ],
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": -20, "stress": "+S"},
        },
        {
            "label": "Give {partner} an ultimatum",
            "description": "'It's me or the bees.'",
            "critical_success": "{partner} picks you and builds the bees a lovely little mansion at the bottom of the garden. The bees send a thank-you jar.",
            "success": "{partner} picks you, with only a small sigh. The bees move out. You win.",
            "mild_success": "{partner} picks you, but visits the bees every evening and talks about them a lot.",
            "mild_failure": "{partner} takes a very long time to decide, then picks the bees, sadly but firmly. It's over.",
            "failure": "{partner} picks the bees. It's over. They keep the wardrobe and the good pillows.",
            "critical_failure": "{partner} picks the bees, and the bees pick your stuff to leave in the street.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"stress": "-L", "happiness": "+M"},
            "failure_effects": {"happiness": -25},
            "failure_sets": {"partner": "single"},
        },
    ],
}
