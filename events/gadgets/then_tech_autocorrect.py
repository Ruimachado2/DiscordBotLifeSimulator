# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_tech_autocorrect [gadgets/after_tech_autocorrect.py]: bake_an_apology on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_tech_autocorrect, when "bake_an_apology" went well.

EVENT = {
    "id": "then_tech_autocorrect",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_tech_autocorrect",
        "option": "bake_an_apology",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Return of the Dish",
    "description": "Your **baked apology was accepted**. Today the dish comes back to your door, washed, with something inside it. Whoever it was has cooked you a reply.",
    "options": [
        {
            "label": "Eat it gratefully",
            "description": "Whatever it is.",
            "critical_success": "It's a treacle tart of such tenderness that you're friends for life.",
            "success": "A lovely pie and a lovelier note.",
            "mild_success": "It's fine, with a note that says 'your turn to think'.",
            "mild_failure": "It's very chewy and you must report back.",
            "failure": "There is a great deal of nutmeg, and a message in it.",
            "critical_failure": "You break a tooth on a cherry stone and must explain it very carefully.",
            "effects": {"happiness": "+M", "social": "+S", "health": "+S"},
            "failure_effects": {"stress": "+S", "health": "-S"},
        },
        {
            "label": "Send it back refilled",
            "description": "Keep the dish going round.",
            "critical_success": "The dish goes back and forth all month and soon half the town wants in on it.",
            "success": "Your second effort is warmly received.",
            "mild_success": "It goes well, though you're now committed to weekly baking.",
            "mild_failure": "You send a recipe they already sent you.",
            "failure": "Your text to say it's coming is autocorrected into nonsense.",
            "critical_failure": "The dish arrives in pieces, and it was their grandmother's.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-S",
            },
        },
        {
            "label": "Write a thank-you by hand",
            "description": "No phone involved.",
            "critical_success": "Your letter is so fine that they keep it on the mantelpiece and tell you so with tears.",
            "success": "A warm note, safely delivered.",
            "mild_success": "They like it, but can't make out one word.",
            "mild_failure": "They think a letter is very formal and worry.",
            "failure": "The word they can't read looks a lot like 'ghastly'.",
            "critical_failure": "You post it to the wrong person, who now wants to talk about what you said.",
            "effects": {"social": "+S", "stress": "-S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
    ],
}
