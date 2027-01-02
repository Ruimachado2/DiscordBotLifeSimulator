# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_sport_darts_double_top [sports_and_competitions/after_sport_darts_double_top.py]: ask_him_for_lessons on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_sport_darts_double_top, when "ask_him_for_lessons" went well.

EVENT = {
    "id": "then_sport_darts_double_top",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_sport_darts_double_top",
        "option": "ask_him_for_lessons",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "An Insult to Gary",
    "description": "**Gary's darts lessons left their mark on you.** Now a man at the pub says Gary couldn't teach a fish to swim, and Gary is looking at you with enormous, pleading eyes.",
    "options": [
        {
            "label": "Defend his honour",
            "description": "One dart settles it",
            "critical_success": "Double top, first go. The man pays up on the spot and Gary has to sit down.",
            "success": "A tidy score. The man takes it back.",
            "mild_success": "You beat him by one, and he calls it luck.",
            "mild_failure": "You stand beautifully and miss.",
            "failure": "Your dart bounces off the wire into a pint.",
            "critical_failure": "Your dart pins the man's coat to the wall, and you're paying for the coat.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Make it about teaching",
            "description": "Let the man have a lesson",
            "critical_success": "Gary gives the man a lesson, and within the hour they're best friends and buying your drinks all night.",
            "success": "The man learns to stand properly and admits it's something.",
            "mild_success": "The man agrees to one lesson, under protest.",
            "mild_failure": "The lesson is mostly about Gary's childhood, again.",
            "failure": "The man asks you to teach him instead, and Gary's face falls.",
            "critical_failure": "All three of you fall out over elbows.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Stay out of it",
            "description": "It's not your fight",
            "critical_success": "Gary wins the argument himself with a speech so fine that you applaud, and he thanks you for believing in him.",
            "success": "Everyone forgets about it by closing time.",
            "mild_success": "Everyone forgets about it, though Gary keeps glancing at you.",
            "mild_failure": "Gary says 'I see' in a small voice.",
            "failure": "The man takes your silence as a vote for him.",
            "critical_failure": "Gary tells the whole pub your elbows are your own fault.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
