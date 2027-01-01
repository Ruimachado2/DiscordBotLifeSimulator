# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_freak_frozen_lolly_tongue [freak_accidents/after_freak_frozen_lolly_tongue.py]: phone_a_friend on a loss (in 2 to 8 days)
# --- End of story links ---

# A lolly straight from the freezer, a rash decision and a sticky situation.

EVENT = {
    "id": "freak_frozen_lolly_tongue",
    "title": "The Lolly That Wouldn't Let Go",
    "description": (
        "It's the hottest day of the year and {name} has grabbed an ice lolly straight from the "
        "back of the freezer, the one that has been there since the last government. It is blue. "
        "It has frost on it. You lick it, and it licks you right back.\n\n"
        "Your tongue is now attached to a lolly, and the lolly is attached to nothing at all."
    ),
    "options": [
        {
            "label": "Pull it off quickly",
            "description": "Like a plaster. Short and sharp.",
            "critical_success": "It comes away clean with a satisfying pop and a bonus layer of blue. You feel oddly refreshed.",
            "success": "A sharp yank and it's free. Your tongue is blue for the afternoon and fine.",
            "mild_success": "It comes off with a small bit of you attached. It stings but you'll live.",
            "mild_failure": "You pull, it pulls, and neither of you gives way for a long, painful minute.",
            "failure": "You rip off a bit of tongue. It hurts and the lolly is ruined.",
            "critical_failure": "You pull it off, but the lolly flies across the room and lands in a cat's bowl. The cat licks it and the same thing happens to the cat.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Run it under the warm tap",
            "description": "Patient, careful, a bit damp.",
            "critical_success": "The lolly slides off gently and the water turns a lovely shade of blue. You feel clever.",
            "success": "A minute of warm water and it releases. You use the rest to make tea.",
            "mild_success": "It works, but you're bent over the sink for ten minutes and someone sees you.",
            "mild_failure": "The tap gets very hot very suddenly. The lolly lets go and so does your composure.",
            "failure": "The tap sprays everywhere and you're soaked. The lolly is still stuck.",
            "critical_failure": "The tap comes off the wall. There is a fountain. The lolly is the least of your problems.",
            "money_lost": {"critical_failure": -150},
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Phone a friend",
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "{friend} comes straight round with warm water, laughs only for a minute and stays for tea.",
                    "failure": "{friend} takes a photo for the group chat before helping. {friend} calls this friendship.",
                }
            ],
            "description": "Face to face, at a distance.",
            "critical_success": "Your friend arrives with a flask of warm water, a camera and a very kind heart. You're free and have a story.",
            "success": "A friend helps, laughs and hands you a mug of tea. Not a bad afternoon.",
            "mild_success": "Your friend can't stop laughing for ten minutes, then helps.",
            "mild_failure": "You can't speak with a lolly on your tongue, so you send a text. They think you are in danger.",
            "failure": "The friend takes a photo for the group chat before helping. It goes down badly.",
            "critical_failure": "Your friend shows up with three other friends. They all want a photo.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Wait it out",
            "description": "It'll melt eventually.",
            "critical_success": "You sit calmly, the lolly melts, and you find three pounds in the sofa while waiting.",
            "success": "Four minutes of staring at a wall and you are free. A peaceful little break.",
            "mild_success": "It takes a quarter of an hour, but it drops off by itself.",
            "mild_failure": "The lolly melts onto your top, which is now blue and sticky for ever.",
            "failure": "Half an hour passes and the lolly is still there. Your jaw aches.",
            "critical_failure": "The postman knocks, sees you, and tries not to laugh. You can't tell him to stop.",
            "checks": {"stress": -1},
            "money_lost": {"mild_failure": "-XS"},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": 3},
        },
        {
            "label": "Ask the toaster to warm it",
            "description": "Gently. On its lowest setting.",
            "conditions": {"flags": ["pet_toaster"]},
            "critical_success": "The toaster breathes a soft warm breath. The lolly lets go, and there is a crumpet afterwards.",
            "success": "The toaster glows gently beside your face and the lolly slides off.",
            "mild_success": "It works, though your eyebrows are lightly toasted.",
            "mild_failure": "The toaster gets carried away with the crumpets and forgets you.",
            "failure": "The toaster goes to setting six. The lolly lets go and so, nearly, does your nose.",
            "critical_failure": "You now have a lolly stuck to your tongue and a crumpet stuck to the lolly.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
        },
    ],
}
