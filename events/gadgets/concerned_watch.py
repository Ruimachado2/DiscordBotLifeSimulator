# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_tech_concerned_watch [gadgets/after_tech_concerned_watch.py]: take_it_off on a loss (in 2 to 8 days)
#   after_tech_concerned_watch_well [gadgets/after_tech_concerned_watch_well.py]: take_it_off on a win (in 2 to 8 days)
# --- End of story links ---

# Your Watch Is Concerned

EVENT = {
    "id": "tech_concerned_watch",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Your Watch Is Concerned",
    "description": (
        "A fitness watch from a lucky dip has started speaking like a worried PE teacher. It "
        "has noticed you sitting down and would like a word."
    ),
    "options": [
        {
            "label": "Do the steps",
            "description": "Ten thousand. Go.",
            "critical_success": "You do it easily and keep going. The watch blows a tiny whistle and cries with pride.",
            "success": "Target met. It gives you a gold star on a very small screen.",
            "mild_success": "You manage half, and it says half is a start.",
            "mild_failure": "You walk into a lamp post while checking the number.",
            "failure": "A blister, a stitch and it still wants four thousand more.",
            "critical_failure": "It says 'one more lap' two hundred times and you believe it every time. You drop on the hard shoulder. The watch records a personal best.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+L", "health": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "sets": {"flags": ["mood_pumped"]},
            "text_variants": [
                {
                    "conditions": {"experiences": ["ran_a_10k"]},
                    "success": "You've run a 10K; you do this before breakfast. The watch is a bit put out that you didn't need it.",
                    "failure": "A blister and a stitch. The watch asks whether that 10K was really you.",
                },
            ],
            "deadly": "Walked round the ring road until they dropped",
        },
        {
            "label": "Shake your arm",
            "description": "It'll never know.",
            "critical_success": "It records a world record. You receive a medal in the post and keep a straight face.",
            "success": "Ten thousand steps from the comfort of a chair. It's thrilled for you.",
            "mild_success": "A few thousand, and a tired wrist.",
            "mild_failure": "It asks why you're climbing stairs sideways.",
            "failure": "It knows. It says it isn't angry, only disappointed.",
            "critical_failure": "Your shaking arm sweeps a whole shelf of ornaments to the floor.",
            "money_lost": {"critical_failure": "-S"},
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Take it off",
            "description": "Stop being watched by a watch.",
            "critical_success": "Free at last, you go for a walk because you feel like it, and it's the best one ever.",
            "success": "Quiet on the wrist. You enjoy a long sit.",
            "mild_success": "It shouts from the table for a bit.",
            "mild_failure": "You keep looking at your bare wrist to see how you're doing.",
            "failure": "It tells your phone, which tells you, repeatedly.",
            "critical_failure": "It blows its whistle all night until you put it back on and apologise.",
            "difficulty": "easy",
            "effects": {"stress": "-M", "fitness": "-XS"},
        },
    ],
}
