# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_geese_royal_summons [geese/after_geese_royal_summons.py]: say_you_ve_a_prior_engagement on a loss (in 2 to 8 days)
# --- End of story links ---

# The friendly way into the Goose King's Court (events/goose_court/).

EVENT = {
    "id": "geese_royal_summons",
    "title": "By Royal Honk",
    "weight": 0.4,
    "once": True,
    "conditions": {"rep": {"geese": {"min": 6}}},
    "description": "A goose in a sash is on your step with a scroll. You're summoned to the Goose King's Court, it says, as an honoured guest, for as long as it pleases the king.\n\nA small, very upright boat is waiting in the road. There's no water in the road.",
    "options": [
        {
            "label": "Get in the boat",
            "description": "It'd be rude not to.",
            "critical_success": "Forty geese honk together, and the boat lifts off the road. The whole street salutes. You feel tremendous.",
            "success": "The boat glides off down the road. You don't ask how. You're a guest.",
            "mild_success": "It's a tight fit, and a bit damp, but you're on your way.",
            "mild_failure": "You step in on the wrong side. It's the king's side. You're on your way, in silence.",
            "failure": "You sit on the scroll, then on the goose. The boat leaves with you regardless.",
            "critical_failure_effects": {"health": -20},
            "critical_failure": "You fall in, over, and out of the boat, and are fetched along behind it on a rope.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": 15},
            "sets": {"place": "goose_court"},
            "failure_sets": {"place": "goose_court"},
        },
        {
            "label": "Send your regrets, with bread",
            "description": "It must be very good bread.",
            "critical_success": "The herald weeps at the crust. The king sends word that you're excused, for ever, with honour.",
            "success": "It's a fine loaf, and the regrets are accepted.",
            "mild_success": "The regrets are accepted. The loaf is 'noted'.",
            "mild_failure": "The loaf is sliced. The herald looks at you as if you'd slapped him.",
            "failure": "It's yesterday's bread. He can tell.",
            "critical_failure": "It's a baguette. There was a war about that.",
            "checks": {"happiness": 1},
            "effects": {"money": "-XS", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Say you're already busy",
            "key": "say_you_ve_a_prior_engagement",
            "description": "You are. With your sofa.",
            "critical_success": "The herald checks his list and finds the sofa on it. He bows to you both.",
            "success": "He makes a note, folds himself in half and leaves.",
            "mild_success": "He looks past you at the sofa for a long moment, then goes.",
            "mild_failure": "He asks the sofa's name.",
            "failure": "He says the last king who was kept waiting is not a king now.",
            "critical_failure": "He waits. He's still there on Thursday.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
