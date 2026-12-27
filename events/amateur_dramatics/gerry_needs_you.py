# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   play_teen_understudy [amateur_dramatics/teen_understudy.py]: warn_him_about_the_prawn on a win (in 10 to 30 days)
# --- End of story links ---

# Gerry Needs a Word

EVENT = {
    "id": "play_gerry_needs_you",
    "title": "Gerry Needs a Word",
    "description": "Gerry has asked for you. He's been offered the old butler's part, and he has never played anyone over thirty. He's sitting in the Scout hut with the script upside down.",
    "after": {
        "event": "play_teen_understudy",
        "option": "warn_him_about_the_prawn",
        "outcome": "win",
        "in_days": [10, 30],
    },
    "once": True,
    "options": [
        {
            "label": "Teach him to be old",
            "description": "He's had no practice.",
            "critical_success": "He's magnificent. In the programme he dedicates the performance to you, in bold.",
            "success": "He gets the stoop, then the cough. A natural, at seventy-four.",
            "mild_success": "He manages old from the waist up.",
            "mild_failure": "He keeps leaping over the sofa.",
            "failure": "He decides you've been making him look ancient.",
            "critical_failure": "He plays the butler as a young hero in a butler's coat, and tells everyone it was your idea.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Run his lines with him",
            "description": "Just the one page.",
            "critical_success": "He knows them by teatime and slips you a little something for your trouble.",
            "success": "A tidy afternoon of 'You rang?'.",
            "mild_success": "He knows most of them, in the wrong order.",
            "mild_failure": "He only learns yours.",
            "failure": "He nods off and you're locked in the hut with him.",
            "critical_failure": "He learns the murderer's lines and won't give them back.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Tell him he's still the hero",
            "description": "A kind fib.",
            "critical_success": "He's so cheered that he plays the butler as the hero's loving grandad, and brings the house down.",
            "success": "He perks up no end and buys you chips.",
            "mild_success": "He half believes it.",
            "mild_failure": "He asks you to tell the director.",
            "failure": "The director hears, and holds you responsible.",
            "critical_failure": "He resigns from butlering, loudly, in your name.",
            "effects": {"happiness": "+S"},
            "difficulty": "easy",
        },
    ],
}
