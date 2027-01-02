# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fete_marrow_at_home [village_fete/marrow_at_home.py]: pick_it_up_to_judge on a big win (in 1 to 4 days)
# --- End of story links ---

# Guess the Weight of the Marrow

EVENT = {
    "id": "fete_giant_marrow",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "weight": 0.8,
    "title": "Guess the Weight of the Marrow",
    "description": "A marrow the size of a sleeping child lies on a velvet cloth. The closest guess takes it home, and people are studying it from all sides.",
    "options": [
        {
            "label": "Pick it up to judge",
            "description": "Strictly forbidden, probably.",
            "critical_success": "You name it to the ounce. The crowd gasps, and you win the marrow and the cash that goes with it.",
            "success": "Your guess is closest! The marrow is yours, good luck to you.",
            "mild_success": "Second closest. You win a courgette, which is the marrow's little sibling.",
            "mild_failure": "You're told off for handling and your guess is struck out.",
            "failure": "You drop it on your foot.",
            "critical_failure": "You pick it up. It falls the wrong way. The marrow lands on top of you and wins Best in Show, and the person who grew it for fifteen months is quietly very proud.",
            "effects": {"happiness": "+M", "fitness": "+XS"},
            "failure_effects": {"health": -15},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "deadly": "Crushed by a champion marrow",
        },
        {
            "label": "Do the mathematics",
            "description": "Volume, density, confidence.",
            "critical_success": "Your sums are so beautiful that the judges frame them. You're exactly right, and there's a cash prize.",
            "success": "Within a few grams. Who says sums never come in useful?",
            "mild_success": "Close, but someone's gran did better just by looking.",
            "mild_failure": "You made a mistake in your sums. You guess the weight of a small car.",
            "failure": "You're still calculating when they announce the winner.",
            "critical_failure": "Your answer is a negative number, and they read it out.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["degree"]},
                    "success": "You didn't study marrows, but your degree helps. You're only a few grams out.",
                    "failure": "You're still writing out your method, with references, when they announce the winner.",
                }
            ],
        },
        {
            "label": "Ask the marrow",
            "description": "Lean in and listen.",
            "critical_success": "It whispers the number, and it's exactly right. You never talk about it.",
            "success": "A number pops into your head. It's very nearly correct.",
            "mild_success": "You hear a number, but it might have been the loudspeaker.",
            "mild_failure": "The marrow says nothing. People watch you wait.",
            "failure": "You say the number you heard. It was the marrow's age.",
            "critical_failure": "The grower thinks you want to steal the marrow, and follows you around all day.",
            "effects": {"happiness": "+S"},
            "checks": {"happiness": 1},
            "conditions": {"personality": {"curious": {"min": 1}}},
            "text_variants": [
                {
                    "conditions": {"flags": ["mut_telepathy"]},
                    "success": "The marrow has a very slow, green mind, and it knows its own weight almost exactly.",
                    "failure": "You read the marrow's mind. It is thinking about rain, and nothing with numbers in it.",
                }
            ],
        },
    ],
}
