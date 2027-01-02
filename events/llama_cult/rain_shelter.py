# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_llama_rain_shelter [llama_cult/after_llama_rain_shelter.py]: borrow_their_umbrella on a win (in 2 to 8 days)
#   after_llama_rain_shelter_badly [llama_cult/after_llama_rain_shelter_badly.py]: borrow_their_umbrella on a loss (in 2 to 8 days)
# --- End of story links ---

# Caught in the rain outside the cult's hall.

EVENT = {
    "id": "llama_rain_shelter",
    "title": "Shelter From the Rain",
    "description": "The sky opens just as you pass a small hall with a llama painted on the door, not very well. The door swings open. 'You look wet,' says a kindly man in beige. 'We have towels. Some of us have towels to spare for life.'",
    "faction": "cult",
    "options": [
        {
            "label": "Ask for a towel for life",
            "description": "That means membership. You know it does.",
            "conditions": {"flags": ["-llama_follower"]},
            "critical_success": "They give you the fluffiest towel in the hall and your own peg. You're a follower now, and very dry.",
            "success": "A towel, a mug of soup and a warm welcome. You've joined the flock.",
            "mild_success": "The towel is thin but the welcome isn't. You're in.",
            "mild_failure": "The towels for life have run out. They lend you a tea towel and no membership.",
            "failure": "You drip on the list of members until the ink runs. Your name doesn't go in.",
            "critical_failure": "You wring your coat out over the sacred cushion. The door closes behind you, with you outside it.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": "-XS"},
            "sets": {"flags": ["llama_follower"]},
        },
        {
            "label": "Shelter until it stops",
            "description": "It can't rain for ever.",
            "critical_success": "The rain stops at once and a rainbow lands on the hall. They give you the credit and a flapjack.",
            "success": "You dry off, chat politely and leave a free person.",
            "mild_success": "You dry off while somebody reads you the minutes.",
            "mild_failure": "The rain goes on for hours, and so does the man.",
            "failure": "You are seated next to the damp robes and leave wetter.",
            "critical_failure": "You nod off and wake up wearing a robe. It takes some explaining to get out of it.",
            "text_variants": [
                {
                    "conditions": {"flags": ["llama_follower"]},
                    "success": "You dry off, chat politely and hang the towel back on your own peg.",
                    "critical_failure": "You nod off and wake up wearing somebody else's robe. It takes some explaining, mostly to them.",
                }
            ],
            "checks": {"happiness": 1},
            "effects": {"health": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Run home through it",
            "description": "It's only water.",
            "critical_success": "You run like the wind and arrive glowing, barely damp.",
            "success": "Soaked but full of energy. A decent bit of exercise.",
            "mild_success": "You get home squelching.",
            "mild_failure": "You slip in a puddle in full view of the hall window.",
            "failure": "You catch a cold that will not go away soon.",
            "critical_failure": "You run into Bartholomew, who is also wet and blames you.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Borrow their umbrella",
            "description": "You'll bring it back. Probably.",
            "critical_success": "You return it dried and mended. They're deeply touched.",
            "success": "You bring it back the next day. Everyone's pleased.",
            "mild_success": "You return it, a bit late and a bit bent.",
            "mild_failure": "It only opens indoors.",
            "failure": "It turns inside out and you're left holding a beige stick.",
            "critical_failure": "You lose it. A leaflet arrives daily asking after its health.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
