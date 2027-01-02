# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_consultation [bureaucracy/council_consultation.py]: tick_gravel on a loss (in 2 to 8 days)
# May book:
#   then_council_consultation [bureaucracy/then_council_consultation.py]: switch_to_the_leek on a win (in 2 to 8 days)
# --- End of story links ---

# Follows council_consultation, when "tick_gravel" went badly.

EVENT = {
    "id": "after_council_consultation",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_consultation",
        "option": "tick_gravel",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Gravel Person",
    "description": "You **ticked gravel on the roundabout consultation**, and you haven't heard the last of it. The man from the town hall is back, asking you to speak for gravel at a public meeting.",
    "options": [
        {
            "label": "Defend gravel",
            "description": "Someone has to",
            "critical_success": "Your speech on the quiet dignity of small stones wins the room. There are tears.",
            "success": "You make a sound case and leave with your head high.",
            "mild_success": "A few people concede that gravel is at least tidy.",
            "mild_failure": "You say 'it's nice' four times and sit down.",
            "failure": "The teapot people shout at you and bang a teapot lid.",
            "critical_failure": "You tip the sample bucket over the front row and are asked to sweep it all up.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"social": 1},
            "standing": {
                "critical_success": {"council": "+1"},
                "failure": {"neighbours": "-1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Switch to the leek",
            "description": "Join the winning side",
            "critical_success": "You're welcomed like a lost child and handed a ceremonial leek.",
            "success": "People forgive you instantly.",
            "mild_success": "They take you back, with a small joke at your expense.",
            "mild_failure": "Someone reads your old vote aloud.",
            "failure": "Both sides now say you can't make up your mind.",
            "critical_failure": "The leek is heavy, you're photographed dropping it, and it's on the front page.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S", "stress": "+M"},
            "conduct": "shifty",
        },
        {
            "label": "Stay at home",
            "description": "With the curtains shut",
            "critical_success": "Without you, nobody can remember what gravel is, and the whole thing is forgotten. You have a perfect evening.",
            "success": "A quiet night and no questions.",
            "mild_success": "You hear it was a short meeting.",
            "mild_failure": "They put your name on the gravel stand anyway.",
            "failure": "They hold the meeting on your front step.",
            "critical_failure": "A load of sample gravel is left across your path, with an invoice.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 20},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
