# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fair_high_striker [funfair/high_striker.py]: hit_the_sweet_spot on a big win (in 1 to 3 days)
# May book:
#   fair_strongman_stall [funfair/strongman_stall.py]: teach_him_the_knack on a big win (in 4 to 14 days)
# --- End of story links ---

# The Strongman Takes Notes

EVENT = {
    "id": "fair_strongman_pupil",
    "title": "The Strongman Takes Notes",
    "description": "There's a very large man on your step holding a very small notebook. It's the strongman from the fair. He saw you ring the bell without breaking sweat and he'd like to know how.",
    "after": {
        "event": "fair_high_striker",
        "option": "hit_the_sweet_spot",
        "outcome": "big_win",
        "in_days": [
            1,
            3,
        ],
    },
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "options": [
        {
            "label": "Teach him the knack",
            "description": "It's all in the wrist.",
            "critical_success": "He rings the bell with his little finger and weeps. The fair gives you a share of the day's takings.",
            "success": "He gets it by teatime and pays for the lesson in toffee and coins.",
            "mild_success": "He half gets it, and writes 'wrist??' in the notebook.",
            "mild_failure": "He breaks your mallet, which was your broom.",
            "failure": "He swings in your kitchen. You need a new table.",
            "critical_failure": "He thinks you're tricking him and sulks on your doorstep until it's dark.",
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
            },
            "money_lost": {
                "failure": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Get him to train you instead",
            "description": "A fair swap.",
            "critical_success": "After one afternoon you can open any jar in the street. People queue with marmalade.",
            "success": "You learn a proper swing and feel the difference in your shoulders.",
            "mild_success": "You manage three lifts and a lie down.",
            "mild_failure": "He shouts 'lovely' at everything, including your mistakes.",
            "failure": "You pull something with a long Latin name.",
            "critical_failure": "You drop the practice bell on your foot.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+M",
            },
            "failure_effects": {
                "health": "-S",
            },
        },
        {
            "label": "Say it was luck",
            "description": "Keep your secrets.",
            "critical_success": "He's so moved by your modesty that he gives you his spare leopard-print towel and a free season of goes.",
            "success": "He nods wisely, as though luck were the secret, and leaves happy.",
            "mild_success": "He writes 'luck' and underlines it, puzzled.",
            "mild_failure": "He doesn't believe you and hangs about for an hour.",
            "failure": "He goes round telling everyone you won't share your secret.",
            "critical_failure": "He makes you prove it was luck, over and over, in front of the neighbours.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
    ],
}
