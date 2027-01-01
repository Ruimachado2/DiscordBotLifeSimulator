# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_astronaut_night_bus [celebrity_encounters/astronaut_night_bus.py]: ask_for_her_autograph on a win (in 2 to 8 days)
# May book:
#   then_celeb_astronaut_night_bus [celebrity_encounters/then_celeb_astronaut_night_bus.py]: keep_it_under_your_pillow on a win (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_astronaut_night_bus, when "ask_for_her_autograph" went well.

EVENT = {
    "id": "after_celeb_astronaut_night_bus",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_astronaut_night_bus",
        "option": "ask_for_her_autograph",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "The Autograph Has Admirers",
    "description": "You **got Commander Penelope Starling's autograph** on the night bus, and word has got out. A very keen collector from the Little Bracing Space Society is offering to take it off your hands.",
    "options": [
        {
            "label": "Sell it",
            "description": "Every signature has its price",
            "critical_success": "He bids against himself in excitement, again and again, and you walk away grinning with far more than you dreamed of asking.",
            "success": "A handsome sum and a warm handshake.",
            "mild_success": "A fair price, plus a badge.",
            "mild_failure": "He haggles you down to pocket change.",
            "failure": "He says it's smudged and pays for your trouble in tokens.",
            "critical_failure": "The cheque bounces and the autograph has gone.",
            "critical_success_effects": {"money": 350},
            "effects": {"social": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-M"},
            "conduct": "selfish",
            "money_gained": {
                "critical_success": "+L",
                "success": "+M",
                "mild_success": "+S",
                "mild_failure": "+XS",
            },
        },
        {
            "label": "Show it off at the Society",
            "description": "Keep it, share it",
            "critical_success": "They make you an honorary member and name a small crater on their model after you.",
            "success": "A marvellous evening of tinfoil and stories.",
            "mild_success": "Pleasant, though the slide show is long.",
            "mild_failure": "Nobody believes it's real.",
            "failure": "Somebody spills cocoa on it.",
            "critical_failure": "You're challenged by a rival collector and knock over the model solar system.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"happiness": "-M", "stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Keep it under your pillow",
            "description": "Yours and yours alone",
            "critical_success": "You dream of the Moon every night and wake brimming with purpose.",
            "success": "You sleep beautifully.",
            "mild_success": "It's a bit crinkly, but still lovely.",
            "mild_failure": "You lose it for two days and panic.",
            "failure": "You dribble on it.",
            "critical_failure": "It goes through the wash and comes out as a small white pellet.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"happiness": "-M"},
        },
    ],
}
