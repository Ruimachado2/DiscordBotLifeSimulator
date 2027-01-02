# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_goose_lodger_fridge [goose_lodger/after_goose_lodger_fridge.py]: fit_a_lock_to_the_fridge on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The goose lodger eats the food.

EVENT = {
    "id": "goose_lodger_fridge",
    "title": "That Had Your Name On It",
    "weight": 4,
    "conditions": {"flags": ["goose_lodger"]},
    "description": "You've been looking forward to your leftovers all day. The tub is empty, licked clean, with your name label stuck to the goose's chest.",
    "options": [
        {
            "label": "Have it out with the goose",
            "description": "There was a label.",
            "critical_success": "The goose is very ashamed and cooks you a three-course dinner. It's superb.",
            "success": "It hangs its head and replaces the leftovers with a fresh loaf.",
            "mild_success": "It gives a small honk that might be sorry.",
            "mild_failure": "It points at the label, then at itself. It thinks it's called that now.",
            "failure": "It bites you and finishes the yoghurt while looking you in the eye.",
            "critical_failure": "It reports you to the other geese for shouting. They leave notes.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Fit a lock to the fridge",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_spare_key_hunt",
                            },
                        ],
                    },
                    "failure": "You've had trouble with keys before. The fridge key is inside the fridge, and you pay someone to open it.",
                },
                {
                    "conditions": {
                        "flags": [
                            "pet_toaster",
                        ],
                    },
                    "success": "The lock holds, and Crumbles stands guard. The goose looks at the toaster for hours and blinks first.",
                },
            ],
            "description": "A small one, with a key.",
            "critical_success": "The lock is perfect. Your food is safe and your shopping bill drops.",
            "success": "The lock holds. The goose stares at it for hours.",
            "mild_success": "The lock holds, though you keep losing the key.",
            "mild_failure": "The goose picks the lock in under a minute.",
            "failure": "You lock the fridge with the key inside and pay for someone to open it.",
            "critical_failure": "The goose eats the key, then the butter.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S"},
            "failure_effects": {"money": "-S", "stress": "+S"},
        },
        {
            "label": "Go hungry and say nothing",
            "description": "Keep the peace.",
            "critical_success": "A neighbour brings you a hot pie, as if they knew. You eat it in the shed.",
            "success": "You make toast. It's good toast.",
            "mild_success": "You have crackers. The goose has one too.",
            "mild_failure": "You go to bed hungry and dream of leftovers.",
            "failure": "You faint in the queue at the shop.",
            "critical_failure": "The goose takes your silence as an invitation and eats tomorrow's as well.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": -15, "happiness": "-S"},
        },
    ],
}
