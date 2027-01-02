# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_cook_school_seconds [cast/cook_school_seconds.py]: ask_for_the_recipe on a win (in 8 to 25 days)
# May book:
#   cast_cook_she_knows [cast/cook_she_knows.py]: use_margarine on a win (in 6 to 18 days), if its conditions hold
# --- End of story links ---

# The recipe on the napkin gets its first real outing.

EVENT = {
    "id": "cast_cook_the_napkin",
    "title": "The Recipe on the Napkin",
    "conditions": {
        "cast": {
            "cook": "met",
        },
    },
    "after": {
        "event": "cast_cook_school_seconds",
        "option": "ask_for_the_recipe",
        "outcome": "win",
        "in_days": [
            8,
            25,
        ],
    },
    "once": True,
    "description": "There's a napkin in your pocket, a bit sticky: {cook}'s crumble recipe in her own handwriting, amounts and all. Tonight seems the night. There's a line at the bottom you hadn't noticed: DON'T YOU DARE USE MARGARINE.",
    "options": [
        {
            "label": "Follow it to the letter",
            "description": "Butter. Real butter.",
            "critical_success": "It's her crumble, exactly. Grown-ups who haven't smiled since spring ask for seconds.",
            "success": "A proper crumble. There is none left for tomorrow.",
            "mild_success": "Pretty good, a bit pale.",
            "mild_failure": "You misread 'tsp' and it shows.",
            "failure": "The top is lovely and the bottom is charcoal.",
            "critical_failure": "The smoke alarm goes off and you have to pay for a new dish.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+L",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-XS",
            },
            "sets": {
                "cast": {
                    "cook": "+1",
                },
            },
        },
        {
            "label": "Improve on it",
            "description": "What could she know?",
            "critical_success": "Your twist is so good that a note appears under the door: 'Fine. I'll allow it. C.'",
            "success": "A splash of something extra, and it's a triumph.",
            "mild_success": "It's different. Not better. Different.",
            "mild_failure": "You added too much of everything.",
            "failure": "It tastes of showing off and cloves.",
            "critical_failure": "It sets like a paving slab. You somehow know that {cook} knows.",
            "checks": {
                "intelligence": 1,
                "happiness": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "failure_effects": {
                "health": -15,
            },
            "sets": {
                "cast": {
                    "cook": "+2",
                },
            },
            "failure_sets": {
                "cast": {
                    "cook": "-2",
                },
            },
        },
        {
            "label": "Use margarine",
            "description": "She'll never know.",
            "critical_success": "Against all reason it's delicious, and nobody, not even she, seems to find out.",
            "success": "It's fine. You feel like an outlaw.",
            "mild_success": "It's edible and you feel watched.",
            "mild_failure": "It comes out oddly shiny.",
            "failure": "There's a single sharp knock at the window. Nobody there. The crumble sinks.",
            "critical_failure": "You wake to a note on the pillow that just says 'MARGARINE.'",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "failure_sets": {
                "cast": {
                    "cook": "-1",
                },
            },
        },
    ],
}
