# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_sea_fortune_booth [seaside/after_sea_fortune_booth.py]: put_a_coin_in_anyway on a loss (in 2 to 8 days)
#   after_sea_fortune_booth_well [seaside/after_sea_fortune_booth_well.py]: put_a_coin_in_anyway on a win (in 2 to 8 days)
# --- End of story links ---

# The Clockwork Clairvoyant

EVENT = {
    "id": "sea_fortune_booth",
    "title": "The Clockwork Fortune Teller",
    "description": (
        "At the end of the pier stands a mechanical fortune teller, chipped and dusty. "
        "Her eyes follow you. The sign says she is out of order."
    ),
    "options": [
        {
            "label": "Put a coin in anyway",
            "description": "What's the worst she can say?",
            "critical_success": "She whirrs, winks and hands you a card of such good advice that you feel wonderful.",
            "success": "A card drops: 'You will enjoy your tea.' You do, enormously.",
            "mild_success": "The card says 'Probably'.",
            "mild_failure": "The coin goes in. Nothing comes out.",
            "failure": "The card reads 'Oh dear' and nothing more.",
            "critical_failure": "The card has your name on it and the words 'not the flamingo'.",
            "effects": {"happiness": "+M"},
            "money_lost": {"mild_failure": "-XS", "failure": "-XS"},
            "failure_effects": {"stress": "+S"},
            "critical_success_sets": {"flags": ["mood_inspired"]},
            "critical_failure_sets": {"flags": ["mood_paranoid"]},
        },
        {
            "label": "Fix her",
            "description": "It's probably a loose spring.",
            "critical_success": "She purrs back to life and the pier owner rewards you handsomely. She blows you a kiss.",
            "success": "A spring goes back. She nods her thanks.",
            "mild_success": "Her arm works. Her head still doesn't.",
            "mild_failure": "You are left holding a small cog.",
            "failure": "She spits out a lifetime of unsold fortunes into the wind.",
            "critical_failure": "Her hand comes off in yours as the pier owner rounds the corner.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
            "sets": {"rep": {"appliances": "+1"}},
            "failure_sets": {"rep": {"appliances": "-1"}},
        },
        {
            "label": "Tell her fortune instead",
            "description": "Gaze into your ice cream.",
            "critical_success": "Your reading is so good that a queue forms and fills your hat with coins.",
            "success": "She seems pleased to be asked for once.",
            "mild_success": "You predict rain. It rains.",
            "mild_failure": "Your ice cream drops off the cone while you're telling the future.",
            "failure": "A family watches you talking to a box, and moves along quickly.",
            "critical_failure": "You predict her doom and the lights of the whole pier go out.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
