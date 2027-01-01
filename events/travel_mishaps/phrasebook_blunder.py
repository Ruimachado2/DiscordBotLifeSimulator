# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_travel_phrasebook_blunder [travel_mishaps/after_travel_phrasebook_blunder.py]: mime_a_meal on a loss (in 2 to 8 days)
#   after_travel_phrasebook_blunder_well [travel_mishaps/after_travel_phrasebook_blunder_well.py]: mime_a_meal on a win (in 2 to 8 days)
# --- End of story links ---

# The Phrasebook Blunder

EVENT = {
    "id": "travel_phrasebook_blunder",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Phrasebook Blunder",
    "description": (
        "You are on holiday in a tiny village where nobody speaks English "
        "and you speak nothing else. You have a phrasebook. It is the "
        "wrong language by about two countries.\n\n"
        "The waiter has been standing at your table for ten minutes. He "
        "has stopped smiling and started praying."
    ),
    "options": [
        {
            "label": "Point at random things on the menu",
            "description": "A lucky dip.",
            "critical_success": "You get a feast. The waiter claps and the cook comes out to see who ordered the whole thing.",
            "success": "You receive a delicious plate of something that tastes like roast chicken and sunshine.",
            "mild_success": "You get a bowl of soup and a small, silent trout. It is fine.",
            "mild_failure": "You get four desserts and no dinner.",
            "failure": "You get a plate of something grey. It looks at you. You look at it.",
            "critical_failure": "You order the whole village's lunch. The bill takes a while to read.",
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "health": "+XS"},
            "failure_effects": {"money": "-XS"},
        },
        {
            "label": "Mime a meal",
            "description": "A knife, a fork and a lot of faces.",
            "critical_success": "Your mime is so good the entire restaurant gives you a round of applause and a free pudding.",
            "success": "The waiter nods, understands and brings you a lovely stew and a small glass of something.",
            "mild_success": "He brings you a spoon and a loaf. You are happy.",
            "mild_failure": "You mime 'chicken' and he fetches a live one.",
            "failure": "The waiter thinks you are having a fit and calls the doctor.",
            "critical_failure": "He takes your mime of 'bill please' as a marriage proposal and fetches his sister.",
            "checks": {"social": 1, "fitness": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Say the one phrase you know, very loudly",
            "description": "Confidence is half the battle.",
            "critical_success": "It turns out to be 'two beers, please' in the local tongue by pure fluke. The waiter beams.",
            "success": "The phrase is 'good evening' in the wrong language, but the waiter is charmed by your enthusiasm.",
            "mild_success": "The phrase means 'the donkey is blue'. The waiter nods like a man who understands.",
            "mild_failure": "The phrase means 'I am a teapot'. The waiter pours you some water in sympathy.",
            "failure": "The phrase is a rude insult. The room goes very quiet.",
            "critical_failure": "The phrase is a very rude insult about the waiter's mother. She is standing right behind you.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S"},
            "critical_failure_effects": {"social": -30},
        },
        {
            "label": "Leave and find a sandwich shop",
            "description": "A sandwich is universal.",
            "critical_success": "You find a lovely kiosk and a sandwich so good you write home about it.",
            "success": "A cheese sandwich and a cup of tea sort you out. The shopkeeper is charming.",
            "mild_success": "You get a ham roll and a funny look, which is a fair deal.",
            "mild_failure": "The sandwich shop is closed. The sandwich-shaped hole in your day remains.",
            "failure": "You buy a sandwich that contains an alarming amount of pickled beetroot.",
            "critical_failure": "A seagull takes the sandwich, then your hat, then your will to continue.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"health": "-XS"},
            "money_lost": {"critical_failure": "-XS", "failure": "-XS"},
        },
        {
            "label": "Try your Flumpanian, just in case",
            "description": "It's three words, but you say them beautifully.",
            "conditions": {"flags": ["speaks_flumpanian"]},
            "critical_success": "The waiter's grandmother was Flumpanian. He sits down, cries, and brings you every dish in the house for nothing.",
            "success": "Improbably, 'soup' means soup here too. It is excellent soup.",
            "mild_success": "You get soup. You didn't particularly want soup.",
            "mild_failure": "He thinks you're ordering three soups. There are three soups.",
            "failure": "Your eyebrow means something very different in this valley.",
            "critical_failure": "The word you're proudest of is the one you must never say here. The whole village stands up.",
            "effects": {"happiness": "+M", "social": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
