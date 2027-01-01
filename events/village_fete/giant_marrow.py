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
    "description": "A marrow the size of a sleeping child lies on a velvet cloth. Closest guess takes it home, and people are squinting at it from all angles.",
    "options": [
        {
            "label": "Pick it up to judge",
            "description": "Strictly forbidden, probably.",
            "critical_success": "You name it to the ounce. The crowd gasps, and you win the marrow and the cash that goes with it.",
            "success": "Your guess is closest! The marrow is yours, heaven help you.",
            "mild_success": "Second closest. You win a courgette, which is the marrow's little sibling.",
            "mild_failure": "You're told off for handling and your guess is struck out.",
            "failure": "You drop it on your foot.",
            "critical_failure": "You pick it up. It picks a direction. The marrow lands on top of you and wins Best in Show, and its grower of fifteen months is privately very proud.",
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
            "critical_success": "Your working is so beautiful that the judges frame it. Dead on, with a cash prize.",
            "success": "Within a few grams. Who says sums never come in useful?",
            "mild_success": "Close, but someone's gran was closer by eye.",
            "mild_failure": "You carried a one that should have stayed put. You guess the weight of a small car.",
            "failure": "You're still calculating when they announce the winner.",
            "critical_failure": "Your answer is a negative number, and they read it out.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["degree"]},
                    "success": "Your degree was not in marrows, but it shows. You're within a few grams.",
                    "failure": "You're still writing out your method, with references, when they announce the winner.",
                }
            ],
        },
        {
            "label": "Ask the marrow",
            "description": "Lean in and listen.",
            "critical_success": "It whispers the figure, and it's exactly right. You don't discuss it.",
            "success": "A number pops into your head. It's very nearly correct.",
            "mild_success": "You hear a number, but it might have been the tannoy.",
            "mild_failure": "The marrow says nothing. People watch you wait.",
            "failure": "You say the number you heard. It was the marrow's age.",
            "critical_failure": "The grower takes you for a marrow thief sizing it up, and follows you round all day.",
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
