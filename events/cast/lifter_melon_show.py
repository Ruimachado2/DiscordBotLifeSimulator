# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_lifter_passing_the_elbow [cast/lifter_passing_the_elbow.py]: learn_the_melon_trick on a win (in 4 to 12 days)
# --- End of story links ---

# Bernadette wants the melon trick seen in public.

EVENT = {
    "id": "cast_lifter_melon_show",
    "title": "A Public Melon",
    "conditions": {
        "flags": [
            "item_gym",
        ],
        "cast": {
            "lifter": "met",
        },
    },
    "after": {
        "event": "cast_lifter_passing_the_elbow",
        "option": "learn_the_melon_trick",
        "outcome": "win",
        "in_days": [
            4,
            12,
        ],
    },
    "once": True,
    "description": "{lifter} has printed posters. 'THE MELON,' they say, with a drawing of two elbows. 'ONE DAY ONLY.' Under her name, in the same size letters, is yours.",
    "options": [
        {
            "label": "Do the trick",
            "description": "Elbows out. Think of the melon.",
            "critical_success": "The melon explodes like a firework. The crowd throws coins and Big Winston has to be led away, overcome.",
            "success": "A clean crack in front of everyone. She lifts you over her head.",
            "mild_success": "A small crack, and very generous applause.",
            "mild_failure": "The melon rolls off the table before you touch it.",
            "failure": "You strain and strain. The melon is unmoved.",
            "critical_failure": "It flies out of your arms into the front row, and you're replacing a man's hat.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+S",
                "happiness": "+L",
            },
            "failure_effects": {
                "health": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-XS",
            },
            "sets": {
                "cast": {
                    "lifter": "+1",
                },
                "rep": {
                    "gym_chads": "+1",
                },
            },
        },
        {
            "label": "Do the commentary",
            "description": "Somebody should build the tension.",
            "critical_success": "Your commentary is so stirring that the whole hall is in tears before she's touched the fruit.",
            "success": "You talk it up beautifully. She's never had such an entrance.",
            "mild_success": "You manage a few words about ripeness.",
            "mild_failure": "You give away the ending.",
            "failure": "You call it a marrow.",
            "critical_failure": "You tell the melon's life story until everyone, including her, goes home.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "sets": {
                "cast": {
                    "lifter": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "lifter": "-1",
                },
            },
        },
        {
            "label": "Say you've hurt your elbow",
            "description": "Point at the wrong one.",
            "critical_success": "She's so worried that she cancels the show and spends the day feeding you soup. It does you the world of good.",
            "success": "She does the whole act herself and dedicates it to your elbow.",
            "mild_success": "She believes you, mostly.",
            "mild_failure": "You wave with the bad arm.",
            "failure": "She can tell. Her lip goes.",
            "critical_failure": "She insists on treating it, very thoroughly, until it really does hurt.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "failure_sets": {
                "cast": {
                    "lifter": "-1",
                },
            },
        },
    ],
}
