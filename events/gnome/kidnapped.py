# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   gnome_postcards [gnome/postcards.py]: enjoy_the_trip on a win (next day)
# --- End of story links ---

# Taken in the night by people with a camera.

EVENT = {
    "id": "gnome_kidnapped",
    "title": "Gnome-Napped",
    "forms": ["gnome"],
    "description": "It's two in the morning, and somebody is giggling behind the hedge. A torch. A big bag. 'That one,' whispers a voice. 'With the face.'\n\nYou're lifted off the lawn for the first time in ages. There's a strong smell of crisps.",
    "options": [
        {
            "label": "Enjoy the trip",
            "description": "You haven't been anywhere in ages.",
            "critical_success": "They take you up a mountain for the sunrise. Nobody giggles. They put you back exactly where you were, facing slightly more south.",
            "success": "The pier, the castle, a very big pineapple. They have you home by breakfast, with sand in your boots.",
            "mild_success": "You're photographed outside a chip shop and brought back.",
            "mild_failure": "You see the inside of a bag for a very long time.",
            "failure": "They only wanted to put you on a roundabout. Then they put you on a roundabout.",
            "critical_failure": "They drop you getting over the gate and run. You spend the night looking at the inside of a ditch.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "stress": "-S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Weigh as much as you can",
            "description": "Think of anvils.",
            "critical_success": "One of them hurts his back. They leave the bag behind, and it makes a great shelter from the wind.",
            "success": "'It's stuck down,' says one. You think of anvils until they've gone.",
            "mild_success": "They get as far as the path and give up. You're facing the shed now.",
            "mild_failure": "They swap hands a lot and take you anyway, as far as the next lawn. After an argument, you're home by lunch.",
            "failure": "They're stronger than they sound.",
            "critical_failure": "They fetch a wheelbarrow, and then they drop you out of the wheelbarrow.",
            "checks": {"health": 1},
            "effects": {"health": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Whisper, 'Put me back'",
            "description": "It'll take everything you've got.",
            "critical_success": "They come back in daylight, mow the lawn and never say why. They do it every fortnight.",
            "success": "They put you back, tidy the flowerbed and leave a note saying 'sorry'.",
            "mild_success": "They put you down very, very gently and walk backwards out of the garden.",
            "mild_failure": "One of them hears, and wants to take you even more.",
            "failure": "It comes out as a sort of scraping noise. They think it's the gate.",
            "critical_failure": "They scream and throw you. You travel a surprising distance.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"health": -15, "stress": 15},
            "difficulty": "hard",
        },
    ],
}
