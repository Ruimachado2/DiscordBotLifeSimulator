# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   play_sword_collector [amateur_dramatics/sword_collector.py]: ask_about_the_hum on high success (in 5 to 14 days)
# --- End of story links ---

# The Sword from the Props Box

EVENT = {
    "id": "play_prop_sword",
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Sword from the Props Box",
    "description": "Someone has dug out a wooden sword for the sword fight. Someone else says it isn't wooden. It is very shiny and hums in a low key.",
    "options": [
        {
            "label": "Do the big fight",
            "description": "Rehearsed twice. Nearly.",
            "critical_success": "The sword seems to lead. It's the finest stage fight anyone has seen, and you take a bow you didn't choose.",
            "success": "A thrilling fight with all thumbs accounted for.",
            "mild_success": "You drop it once and style it out.",
            "mild_failure": "You slice the backcloth from top to bottom.",
            "failure": "You whack your own shin and limp through the finale.",
            "critical_failure": "The sword wants an encore. It takes you through the hut, out the door and into the duck pond.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": "-M",
            },
            "critical_failure_sets": {
                "flags": [
                    "mood_soggy",
                ],
            },
            "deadly": "Bowed too deeply at the end of a sword fight and met the sword coming up",
        },
        {
            "label": "Swap it for a baguette",
            "description": "Safety first.",
            "critical_success": "The baguette duel is a sensation and the baker sponsors the whole season.",
            "success": "Huge laughs. Nobody is hurt and lunch is sorted.",
            "mild_success": "It snaps halfway but you fight on with a roll each.",
            "mild_failure": "Your opponent's baguette is a day older and much harder.",
            "failure": "You eat your weapon from nerves and have nothing to fight with.",
            "critical_failure": "The geese get in and take both baguettes and the scene.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "difficulty": "easy",
        },
        {
            "label": "Ask about the hum",
            "description": "Somebody should.",
            "critical_success": "The caretaker tells you everything, goes pale at having done so, and gives you a sweet tin of old coins.",
            "success": "It's on loan from a man who won't give a name. You put it back gently.",
            "mild_success": "Nobody knows, but everyone's glad someone asked.",
            "mild_failure": "The hum gets louder when you talk about it.",
            "failure": "The director says you're being difficult.",
            "critical_failure": "The sword hums your name. You go home early.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
    ],
}
