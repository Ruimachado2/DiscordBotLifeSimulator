# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_geese_founding_day [geese/after_geese_founding_day.py]: cheer_very_loudly_to_make_up_for_it on a win (in 2 to 8 days)
#   after_geese_founding_day_badly [geese/after_geese_founding_day_badly.py]: cheer_very_loudly_to_make_up_for_it on a loss (in 2 to 8 days)
# --- End of story links ---

# A goose public holiday, observed by everyone.

EVENT = {
    "id": "geese_founding_day",
    "title": "It's Founding Day",
    "description": "Nobody told you it was the geese's Founding Day. The shops are shut, the high street is strewn with reeds and a procession is coming. Everybody else is holding a sprig of watercress.\n\nYou are holding nothing.",
    "options": [
        {
            "label": "Find some watercress, fast",
            "description": "Any greenery will do. Will it?",
            "critical_success": "You come back with the finest bunch in town. The procession stops so the eldest goose can admire it.",
            "success": "You find a decent sprig and wave it with everyone else. A lovely morning.",
            "mild_success": "You wave a bit of parsley. It passes at a distance.",
            "mild_failure": "You wave a dandelion. People edge away from you.",
            "failure": "You pull up a prize window box, and its owner is not feeling festive.",
            "critical_failure": "What you're waving is sage and onion. The procession stops dead.",
            "checks": {"intelligence": 1},
            "sets": {"rep": {"geese": "+2"}},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "critical_failure_sets": {"rep": {"geese": "-2"}},
        },
        {
            "label": "Cheer very loudly to make up for it",
            "description": "Volume is a kind of respect.",
            "critical_success": "Your cheer is so hearty that the whole street takes it up. The geese will want you every year.",
            "success": "A good loud hooray. Several geese turn and nod.",
            "mild_success": "You cheer a bit early, but they take it kindly.",
            "mild_failure": "You cheer during the minute's silence.",
            "failure": "Your cheer sounds remarkably like a goose insult.",
            "critical_failure": "Your cheer starts a stampede. The founding banner ends up in a drain.",
            "checks": {"social": 1},
            "effects": {"social": "+L"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
        {
            "label": "Stay indoors until it's over",
            "description": "You can't offend what you don't attend.",
            "critical_success": "You have the nicest quiet day of the year, and find a forgotten biscuit tin.",
            "success": "A peaceful day in with the curtains drawn.",
            "mild_success": "The honking goes on until midnight, but you rest.",
            "mild_failure": "They march past your window four times, looking in.",
            "failure": "A delegation knocks to ask if you're ill. Then again. Then with soup made of weeds.",
            "critical_failure": "The procession halts outside and stays until you come out in your slippers to apologise.",
            "difficulty": "easy",
            "effects": {"stress": "-M", "health": "+S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
