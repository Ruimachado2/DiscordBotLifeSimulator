# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_food_fridge_civilisation [food_disasters/after_food_fridge_civilisation.py]: buy_your_own_mini_fridge on a loss (in 2 to 8 days)
# --- End of story links ---

# The Shared Fridge Civilisation

EVENT = {
    "id": "food_fridge_civilisation",
    "title": "Life in the Fridge",
    "description": (
        "Nobody can remember the last time anyone cleaned the fridge. "
        "Today you open it and find a tiny walled city on the bottom "
        "shelf. The yoghurts have formed a government. A coleslaw is "
        "writing laws.\n\n"
        "A small mouldy flag flies over the butter."
    ),
    "stages": ["young_adult"],
    "options": [
        {
            "label": "Open diplomatic relations",
            "description": "Send an envoy. Probably a cheese string.",
            "critical_success": "The fridge people make you honorary ambassador. They keep your milk fresh for a month as a gesture of peace.",
            "success": "The yoghurts sign a treaty: they keep the bottom shelf, you get the rest. Your friends are very confused but impressed.",
            "mild_success": "Talks go well, but they insist on keeping the butter. It's their capital now.",
            "mild_failure": "The coleslaw takes offence at your envoy and declares a trade war. Your lunch goes missing every day.",
            "failure": "The fridge declares war. Every morning there is a new tiny mouldy flag on your toothbrush.",
            "critical_failure": "The fridge people invade the kitchen, take over the toaster and tax your crisps.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"rep": {"appliances": "+1"}},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "college_fridge_civilisation"}]},
                    "success": "You've dealt with a fridge kingdom before. You know to bow to the cheese first, and the treaty is signed by lunch.",
                    "failure": "Word has come from the last fridge about what you did there. They declare war on sight.",
                },
            ],
        },
        {
            "label": "Clean it out",
            "description": "Rubber gloves. Bin bags. No mercy.",
            "critical_success": "The fridge sparkles. Your friends throw you a party and even do your washing up. A true hero.",
            "success": "The kingdom falls. The fridge is clean. It smells of nothing at all, which is wonderful.",
            "mild_success": "You get most of it, but a small resistance force of hummus escapes behind the cooker.",
            "mild_failure": "You open the yoghurt palace and the smell knocks you clean onto the floor.",
            "failure": "The yoghurts fight to the last pot. You spend two days in bed with a fever, having strange dreams.",
            "critical_failure": "You disturb the ancient lasagne at the back. It breathes on you. You are never quite the same.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-M", "social": "+S"},
            "failure_effects": {"health": -25},
            "deadly": "Overthrown by a yoghurt kingdom in a shared fridge",
        },
        {
            "label": "Write a long university essay on it",
            "key": "write_a_dissertation_on_it",
            "conditions": {"flags": ["student"]},
            "description": "This is science, surely.",
            "critical_success": "Your paper 'Dairy Democracy' wins an award. A university offers to study your fridge, and months of seminars leave you far cleverer than you were. Your friends charge admission.",
            "success": "Your lecturer is amazed. You get a first and a free fridge thermometer.",
            "mild_success": "Good marks, though the examiner wants to know why your appendix smells.",
            "mild_failure": "Your lecturer thinks you made it up. The yoghurts refuse to be interviewed again.",
            "failure": "The coleslaw sues you for using its laws without permission.",
            "critical_failure": "Your fridge findings are published, then taken back, then turned into a joke about students.",
            "checks": {"intelligence": 1},
            "critical_success_effects": {"intelligence": 25},
            "effects": {"intelligence": "+M", "happiness": "+S"},
        },
        {
            "label": "Buy your own mini fridge",
            "description": "Let them have the big one.",
            "critical_success": "Your mini fridge is perfect, cold and entirely free of politics. The big fridge kingdom sends you a polite card.",
            "success": "A tiny fridge under your desk. Peace at last. Your milk is safe.",
            "mild_success": "It works, but it hums all night like a moody bee.",
            "mild_failure": "Two days later a yoghurt colony appears in the mini fridge. They've sent settlers.",
            "failure": "The mini fridge breaks and floods your room with melted ice cream.",
            "critical_failure": "The mini fridge declares independence from both you and the big fridge, and starts its own tiny war.",
            "checks": {"money": 1},
            "effects": {"stress": "-M", "happiness": "+S", "money": "-S"},
            "money_lost": {"failure": "-S"},
        },
    ],
}
