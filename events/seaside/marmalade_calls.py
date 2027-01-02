# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sea_donkey_opinions [seaside/donkey_opinions.py]: have_a_heart_to_heart on a win (in 3 to 10 days)
# --- End of story links ---

# Marmalade Comes to Call

EVENT = {
    "id": "sea_marmalade_calls",
    "title": "Marmalade Comes to Call",
    "after": {
        "event": "sea_donkey_opinions",
        "option": "have_a_heart_to_heart",
        "outcome": "win",
        "in_days": [3, 10],
    },
    "once": True,
    "description": "Hooves on the path. Marmalade, the donkey you had that long, quiet talk with, has come a very long way on her day off, and it looks as though something is on her mind.",
    "options": [
        {
            "label": "Listen to her",
            "description": "Into her ear, again.",
            "critical_success": "An hour of perfect understanding. You both feel better than you have all year.",
            "success": "She leans on you until the trouble passes.",
            "mild_success": "You gather it is about another donkey.",
            "mild_failure": "You nod in the wrong place.",
            "failure": "You say what you would do. She disagrees loudly.",
            "critical_failure": "She tells the whole street, at the top of her voice.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Walk her to the station",
            "description": "The donkey lady will be worried.",
            "critical_success": "The donkey lady is so grateful that she presses a note into your hand.",
            "success": "A pleasant walk and a safe handover.",
            "mild_success": "You get there eventually, stopping at every hedge.",
            "mild_failure": "Marmalade sits down at the crossing.",
            "failure": "She eats a timetable and you are charged for it.",
            "critical_failure": "She boards a train without you.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Offer her a carrot",
            "description": "When in doubt.",
            "critical_success": "It is the carrot of her life. She leaves you a horseshoe for luck.",
            "success": "She accepts and trots home cheered.",
            "mild_success": "She takes it without much feeling.",
            "mild_failure": "She had hoped for more than a carrot.",
            "failure": "It was a parsnip, and she knows.",
            "critical_failure": "She takes the carrot, the bag and your sun hat.",
            "difficulty": "easy",
            "effects": {"happiness": "+S"},
        },
    ],
}
