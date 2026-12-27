# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   park_squirrel_terms [the_park/squirrel_terms.py]: trade on high failure (in 2 to 6 days)
# --- End of story links ---

# The Squirrel Has Your Keys

EVENT = {
    "id": "park_squirrel_keys",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Squirrel Has Your Keys",
    "description": "You put your keys down for one second. A squirrel is now halfway up a horse chestnut, jingling them and maintaining eye contact.",
    "options": [
        {
            "label": "Climb up after it",
            "description": "It's only a tree.",
            "critical_success": "You scale the tree and return with your keys, two conkers and the squirrel's undying respect.",
            "success": "You get the keys back with minor scratches.",
            "mild_success": "You get the keys but lose the keyring.",
            "mild_failure": "You get stuck on the second branch while the squirrel watches.",
            "failure": "A branch gives way and takes your trousers' seat with it.",
            "critical_failure": "You fall, and the squirrel drops the keys down the drain after you.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Trade",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "pet_squirrel_racket", "option": "pay_up", "outcome": "win"}
                        ]
                    },
                    "success": "They know you as a reliable payer of nuts. One peanut, on account, and the keys are yours.",
                },
            ],
            "description": "Everyone has a price.",
            "critical_success": "The squirrel swaps your keys for a biscuit and throws in a lost banknote.",
            "success": "One peanut and the keys are yours.",
            "mild_success": "The squirrel takes the snack and returns most of the keys.",
            "mild_failure": "The squirrel takes the snack and keeps the keys as well.",
            "failure": "Now there are five squirrels, and they have terms.",
            "critical_failure": "The squirrels take your snacks, your keys and your loose change.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "intelligence": "+XS"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Stare it down",
            "description": "Assert dominance.",
            "critical_success": "After an hour the squirrel blinks, climbs down and hands the keys over with a small bow.",
            "success": "It drops the keys out of sheer awkwardness.",
            "mild_success": "It drops the keys in a flowerbed somewhere. You find them eventually.",
            "mild_failure": "You blink first.",
            "failure": "You're still staring at closing time.",
            "critical_failure": "The squirrel wins so thoroughly that you apologise to it. It keeps the keys until spring.",
            "difficulty": "hard",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Send Gerald up",
            "description": "Rodent to rodent.",
            "critical_success": "Gerald returns with your keys and a small bag of the squirrel's savings, which he lets you hold.",
            "success": "A brief word on a branch and the keys drop into your hand.",
            "mild_success": "He gets the keys, minus one he says is his fee.",
            "mild_failure": "Gerald and the squirrel get talking and forget you.",
            "failure": "Gerald takes the squirrel's side.",
            "critical_failure": "Gerald keeps the keys.",
            "conditions": {"cast": {"hamster": {"min": 1}}},
            "effects": {"happiness": "+M", "stress": "-S"},
            "money_gained": {"critical_success": "+S"},
            "sets": {"cast": {"hamster": "+1"}},
            "failure_sets": {"cast": {"hamster": "-1"}},
        },
    ],
}
