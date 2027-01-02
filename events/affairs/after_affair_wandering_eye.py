# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   affair_wandering_eye [affairs/wandering_eye.py]: tell_partner_about_the_flirting on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows affair_wandering_eye, when "tell_partner_about_the_flirting" went badly.

EVENT = {
    "id": "after_affair_wandering_eye",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "affair_wandering_eye",
        "option": "tell_partner_about_the_flirting",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Apology Coffee",
    "description": "You told your partner about the heart drawn in your coffee foam, and it went down badly. Now a flask of coffee has appeared on your step with a note from the café: **'Heard there was trouble. It was only foam.'**",
    "options": [
        {
            "label": "Take the flask back",
            "description": "In person, with a straight face.",
            "critical_success": "The barista draws foam hearts for everyone, always has, and shows you the photos. It's the funniest thing you've heard all year.",
            "success": "You hand it back and talk things through. No hard feelings on either side.",
            "mild_success": "You leave it outside the door and run, which counts.",
            "mild_failure": "The queue recognises you and goes very quiet.",
            "failure": "The barista thought you were the one flirting, and says so loudly.",
            "critical_failure": "You trip on the step and throw cold coffee over the health inspector.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"social": 1},
        },
        {
            "label": "Drink it",
            "description": "It's still warm and it's your order.",
            "critical_success": "Best coffee of your life. There's a free-drinks card under the lid.",
            "success": "Exactly how you like it. You feel forgiven by a flask.",
            "mild_success": "It's good, but you drink it in the shed, to be safe.",
            "mild_failure": "There's a heart in it. You have to stir it away very fast.",
            "failure": "You're seen. The word 'again' is used.",
            "critical_failure": "It's decaf. You've been sent a message.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Learn to make your own",
            "description": "No hearts, no trouble.",
            "critical_success": "You turn out to be brilliant at it, and the neighbours start paying for a cup over the fence.",
            "success": "A decent cup, made at home, with no artwork at all.",
            "mild_success": "It's drinkable. Just.",
            "mild_failure": "The machine hisses at you like a goose.",
            "failure": "You try a swirl and it comes out as a heart. You tip it away, guilty.",
            "critical_failure": "The machine blows up and coffee reaches the ceiling.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
