# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fair_toffee_apple [funfair/toffee_apple.py]: bite_straight_in on a win (in 2 to 8 days)
# --- End of story links ---

# Follows fair_toffee_apple, when "bite_straight_in" went well.

EVENT = {
    "id": "after_fair_toffee_apple",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fair_toffee_apple",
        "option": "bite_straight_in",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "adult",
        "senior",
    ],
    "title": "The Champion's Jaw",
    "description": "You **bit into the unbeatable toffee apple** and came away a winner. The stall woman has tracked you down. A rival stall says it has something harder, and she's putting up her champion.",
    "options": [
        {
            "label": "Accept the challenge",
            "description": "Warm up your jaw.",
            "critical_success": "You crack it in one bite. The crowd roars and you take home the whole prize pot, which has been growing all season.",
            "success": "A mighty crunch and another victory.",
            "mild_success": "You chip it, and the judges count that.",
            "mild_failure": "Your jaw clicks and you retire.",
            "failure": "You bounce off.",
            "critical_failure": "A tooth goes, and the dentist sends the bill.",
            "critical_success_effects": {"money": 300},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"health": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Study their toffee",
            "description": "Know your enemy.",
            "critical_success": "You spot the secret weak spot and teach her. She shares the takings.",
            "success": "You work out it's a matter of angle, and she's delighted.",
            "mild_success": "You learn it's mostly sugar.",
            "mild_failure": "You learn nothing and get sticky.",
            "failure": "You're caught spying behind the stall.",
            "critical_failure": "You lean in too close and leave with it in your hair, then a haircut bill.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Retire unbeaten",
            "description": "A wise champion walks away.",
            "critical_success": "She's so moved by your speech that she gives you a sash and a free pass to the fair.",
            "success": "You bow out with your teeth intact.",
            "mild_success": "She accepts, with a sniff.",
            "mild_failure": "They call you chicken, written in toffee.",
            "failure": "The rival claims victory and tells everyone.",
            "critical_failure": "A toffee apple is left on your doorstep every morning until you give in and pay for the lot.",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-XS", "stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
