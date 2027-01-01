# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_park_metal_detector [the_park/after_park_metal_detector.py]: fetch_the_keeper on a win (in 2 to 8 days)
#   after_park_metal_detector_badly [the_park/after_park_metal_detector_badly.py]: fetch_the_keeper on a loss (in 2 to 8 days)
# --- End of story links ---

# Beeping Under the Flowerbed

EVENT = {
    "id": "park_metal_detector",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Beeping Under the Flowerbed",
    "description": "A man has lent you his metal detector while he goes for a wee. It is beeping wildly over the park's prize flowerbed.",
    "options": [
        {
            "label": "Dig",
            "description": "It could be treasure.",
            "critical_success": "A biscuit tin full of old coins! The museum pays handsomely and the keeper forgives the hole.",
            "success": "You find a few old coins and replant the pansies before anyone notices.",
            "mild_success": "You find one coin and a great many worms.",
            "mild_failure": "It's a ring pull. A big one.",
            "failure": "The keeper finds you knee-deep in his begonias and charges you for them.",
            "critical_failure": "You put the spade through the water main. The new fountain takes you with it, about ninety feet, and then switches off.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "money_gained": {"critical_success": "+L", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "sets": {"rep": {"council": "+1"}},
            "failure_sets": {"rep": {"council": "-1"}},
            "deadly": "Blasted skywards by an underground water main",
        },
        {
            "label": "Fetch the keeper",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "park_keeper_hat", "outcome": "win"}]},
                    "mild_success": "The keeper, who still remembers his hat, promises to dig on Thursday as a special favour.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "park_keeper_hat", "option": "wade", "outcome": "loss"}
                        ]
                    },
                    "mild_failure": "The keeper remembers you and the hat, assumes the worst and confiscates the detector. Its owner is livid.",
                },
            ],
            "description": "Do it properly.",
            "critical_success": "It's the lost mayoral chain! There's a reward, a ceremony and a small sausage roll.",
            "success": "The keeper digs, finds his long-lost trowel and is overjoyed.",
            "mild_success": "The keeper says he'll dig on Thursday. Which Thursday isn't stated.",
            "mild_failure": "The keeper assumes the detector is yours and confiscates it. Its owner is livid.",
            "failure": "You wait an hour while he finds the correct spade.",
            "critical_failure": "It's his secret biscuit hoard. He'll never trust you again.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "money_gained": {"critical_success": "+M"},
            "standing": {"critical_success": {"council": "+2"}},
        },
        {
            "label": "Switch it off",
            "description": "Some things stay buried.",
            "critical_success": "As the beeping stops, a voice from the soil says 'thank you', and you find a note of money under your shoe.",
            "success": "You switch it off and enjoy the quiet.",
            "mild_success": "You switch it off. It beeps once more, sulkily.",
            "mild_failure": "You can't find the switch and it beeps at you all the way round the park.",
            "failure": "The owner returns and accuses you of breaking it.",
            "critical_failure": "The beeping carries on in your head for the rest of the day.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-XS"},
        },
    ],
}
