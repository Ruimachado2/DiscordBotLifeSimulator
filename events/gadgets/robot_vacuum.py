# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   tech_vacuum_next_door [gadgets/vacuum_next_door.py]: let_it_clean on a win (in 3 to 8 days)
# --- End of story links ---

# The Vacuum With a Map

EVENT = {
    "id": "tech_robot_vacuum",
    "stages": ["adult", "senior"],
    "title": "The Vacuum With a Map",
    "description": (
        "A robot vacuum has followed you home. It speaks like a fussy cleaner, has already drawn a map of your ankles and says it has never seen skirting boards like yours."
    ),
    "options": [
        {
            "label": "Let it clean",
            "description": "It means well.",
            "critical_success": "It finds a ring, three coins and a letter from a bank that owes you. It won't take any credit.",
            "success": "You've never seen your floor so clearly. It tuts, but it's proud.",
            "mild_success": "It does the middle and complains about the edges.",
            "mild_failure": "It hoovers up one sock of every pair.",
            "failure": "It tells you exactly what it thinks of how you've been living.",
            "critical_failure": "It eats a curtain and drags down the pole, which will have to be replaced.",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "checks": {"happiness": 1},
            "effects": {"stress": "-M", "health": "+S"},
            "sets": {"rep": {"appliances": "+1"}},
            "text_variants": [
                {
                    "conditions": {"flags": ["pet_toaster"]},
                    "success": "It and Crumbles reach an understanding about crumbs. You've never seen your floor so clearly.",
                    "mild_failure": "It hoovers up one sock of every pair and blames the toaster.",
                },
                {
                    "conditions": {"flags": ["toaster_grudge"]},
                    "failure": "It has been talking to Crumbles. It tells you exactly what it thinks of how you treat appliances.",
                },
            ],
        },
        {
            "label": "Tidy up before it starts",
            "description": "You can't let it see the place like this.",
            "critical_success": "It's so impressed that it retires happy and simply keeps you company.",
            "success": "It gives a grudging little beep of approval.",
            "mild_success": "You did well, it says, except behind the sofa.",
            "mild_failure": "It finds under the bed. You hadn't done under the bed.",
            "failure": "It does your tidying again, visibly, while sighing.",
            "critical_failure": "You do your back in, and it hoovers round you as you lie there.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Show it the door",
            "description": "Politely.",
            "critical_success": "It leaves you a wonderful letter of praise and a tin of its best polish.",
            "success": "It goes, sniffing. The crumbs are yours again.",
            "mild_success": "It goes, but only as far as the step.",
            "mild_failure": "It comes back in through the cat flap of a house that has no cat flap.",
            "failure": "It tells the other appliances you keep a dirty house.",
            "critical_failure": "It goes round the whole street showing people the map.",
            "difficulty": "easy",
            "effects": {"stress": "-XS"},
            "failure_sets": {"rep": {"appliances": "-1"}},
            "text_variants": [
                {
                    "conditions": {"rep": {"appliances": {"max": -3}}},
                    "success": "It goes, sniffing, and says the others warned it about you.",
                    "failure": "It tells the other appliances you keep a dirty house. They add it to your file.",
                },
            ],
        },
        {
            "label": "Introduce it to Crumbles",
            "description": "A cleaner and a crumb maker.",
            "critical_success": "A match made in the kitchen. Crumbs are now an agreed currency and your floor gleams for ever.",
            "success": "They get on famously. Toast above, tidying below.",
            "mild_success": "They're civil. It's a start.",
            "mild_failure": "Crumbles drops crumbs on purpose to see what happens.",
            "failure": "They fall out over the bread bin and you get both sides.",
            "critical_failure": "Crumbles fires a slice, it gets stuck in the brushes and the repair isn't cheap.",
            "money_lost": {"critical_failure": "-S"},
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "sets": {"rep": {"appliances": "+1"}},
            "failure_effects": {"stress": "+S"},
            "conditions": {"flags": ["pet_toaster"]},
        },
    ],
}
