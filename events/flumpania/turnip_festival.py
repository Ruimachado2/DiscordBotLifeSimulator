EVENT = {
    "id": "flumpania_turnip_festival",
    "title": "The Great Turnip Festival",
    "place": "flumpania",
    "description": (
        "Bunting goes up overnight. Every door has a turnip nailed to it. "
        "Today is the Great Turnip Festival, Flumpania's only holiday, "
        "which happens whenever the swan feels like it."
    ),
    "options": [
        {
            "label": "Enter the turnip-carving contest",
            "description": "Last year's winner carved the Grand Duke. In a turnip.",
            "critical_success": "You carve a perfect turnip swan. The real swan bows to it. You win the Golden Turnip and are carried round the square on a cart.",
            "success": "Your carving of a goat takes second place. The goat it's modelled on is furious, but the judges love it.",
            "mild_success": "Your turnip owl gets an honourable mention and a ribbon. The ribbon is also a turnip.",
            "mild_failure": "Your carving is meant to be a castle. Judges think it's a potato. In Flumpania, that's an insult to both.",
            "failure": "You carve a turnip into a turnip. The judges say it's 'just a copy'. You're asked to stand at the back.",
            "critical_failure": "The carving knife slips and you carve a small chunk out of your thumb. The turnip is unharmed. It wins a prize.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "critical_failure_effects": {"health": "-S"},
            "critical_success_sets": {"flags": ["item_golden_turnip"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["speaks_flumpanian"]},
                    "success": "You explain your goat carving in three words and two eyebrows. It takes second place, and the judges are moved.",
                    "failure": "You explain your carving with the wrong eyebrow. The judges believe you have carved their mother.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "season_spooky_pumpkin_contest",
                                "option": "carve_a_masterpiece",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The pumpkin was good practice. Your goat takes second place and the real goat is furious.",
                    "failure": "You won with a pumpkin once. A turnip is not a pumpkin, and the judges say 'just a copy'.",
                },
            ],
        },
        {
            "label": "Eat the ceremonial turnip",
            "description": "Tradition says the bravest guest eats it raw.",
            "critical_success": "You eat the whole ceremonial turnip in one go. The crowd roars. You are declared Bravest Guest and given a sash.",
            "success": "You crunch through the turnip to great applause. It tastes like a turnip, which is the point.",
            "mild_success": "You manage half before your jaw gives up. They call it 'a solid effort' and let you sit down.",
            "mild_failure": "You take one bite and pull a face. The crowd gasps. In Flumpania, that face means something rude.",
            "failure": "The ceremonial turnip is three years old. You're unwell for a whole day, mostly in a ditch.",
            "critical_failure": "You choke on the ceremonial turnip. A goat performs the Heimlich manoeuvre. You'll never live it down.",
            "checks": {"health": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": -20},
        },
        {
            "label": "Hide from the festivities",
            "description": "Too much turnip. You need a quiet day.",
            "critical_success": "You find a hidden garden behind the festival, full of lavender and silence. You nap in a hammock all afternoon.",
            "success": "You spend a peaceful day in your room with a book. Distant cheering. Distant turnips. Lovely.",
            "mild_success": "You hide, mostly. A parade marches past your window twice, but you get some rest.",
            "mild_failure": "The festival comes to you. Thirty people knock to give you a turnip each. You have nowhere to put them.",
            "failure": "Hiding from the Turnip Festival is illegal. You're found and made to dance in the square as punishment.",
            "critical_failure": "You hide in a turnip cart. It's the festival float. You're paraded through town, then tipped into the river with the turnips.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
