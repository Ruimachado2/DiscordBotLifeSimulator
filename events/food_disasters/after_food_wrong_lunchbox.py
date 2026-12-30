# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_wrong_lunchbox [food_disasters/wrong_lunchbox.py]: hunt_down_the_owner on a win (in 2 to 8 days)
# --- End of story links ---

# Follows food_wrong_lunchbox, when "hunt_down_the_owner" went well.

EVENT = {
    "id": "after_food_wrong_lunchbox",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_wrong_lunchbox",
        "option": "hunt_down_the_owner",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "The Owner of Thursday",
    "description": "You **tracked down the owner of that lunchbox** and it ended pleasantly. A new tub now appears with your name on it, labelled 'Friday'. There's a note: they're entering a cooking contest and need a taster.",
    "options": [
        {
            "label": "Be an honest taster",
            "description": "Tell them about the radish.",
            "critical_success": "Your notes are so good that they win, and insist on splitting the prize.",
            "success": "They're grateful, tweak the recipe and feed you splendidly.",
            "mild_success": "They take most of it well.",
            "mild_failure": "You mention salt and they go very quiet.",
            "failure": "You say it needs something, and can't say what.",
            "critical_failure": "You're ill on the judging day and they blame your advice.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Just say it's lovely",
            "description": "Every mouthful.",
            "critical_success": "It really is lovely, and they keep you in lunches for a month.",
            "success": "They beam, and you eat well.",
            "mild_success": "They're pleased, though they ask which bit.",
            "mild_failure": "They know you didn't finish it.",
            "failure": "They enter the worst one on your praise.",
            "critical_failure": "They name it after you, on a banner, and it comes last.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
            "checks": {"social": 1},
            "conduct": "shifty",
        },
        {
            "label": "Offer a sandwich in return",
            "description": "Fair's fair.",
            "critical_success": "Your sandwich inspires their winning entry, and they bring you the rosette and a treat.",
            "success": "A happy swap, and both of you are full.",
            "mild_success": "They eat it politely.",
            "mild_failure": "It's the last of the cheese and it was past it.",
            "failure": "You drop it on the way over.",
            "critical_failure": "They're so insulted by it that the tubs stop for good.",
            "effects": {"social": "+S", "health": "+XS"},
            "failure_effects": {"social": "-S", "stress": "+XS"},
        },
    ],
}
