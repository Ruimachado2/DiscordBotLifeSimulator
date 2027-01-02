# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_wed_incoming_bouquet [weddings/after_wed_incoming_bouquet.py]: ask_them_to_cut_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_wed_incoming_bouquet, when "ask_them_to_cut_it" went badly.

EVENT = {
    "id": "then_wed_incoming_bouquet",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_wed_incoming_bouquet",
        "option": "ask_them_to_cut_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Aren't You the Bouquet?",
    "description": "**The happy couple would not cut your bouquet moment.** A complete stranger has now stopped you in the street: she's getting married, and it would mean the world if you'd come and stand very still.",
    "options": [
        {
            "label": "Accept the booking",
            "description": "She wants the famous one",
            "critical_success": "You take it in the face to wild applause and are paid a proper fee for appearing.",
            "success": "You stand beautifully and get cake.",
            "mild_success": "You flinch, but they still get a laugh.",
            "mild_failure": "She wants five rehearsals.",
            "failure": "She throws peonies. Large ones.",
            "critical_failure": "You take the bouquet, the bridesmaid and the cake, and you're billed for one of them.",
            "effects": {"happiness": "+S", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "This time, catch it",
            "description": "Change your story",
            "critical_success": "A clean, one-handed catch, like in a film. Everyone forgets the old clip and you're a hero.",
            "success": "You catch it. You've changed history.",
            "mild_success": "You catch half.",
            "mild_failure": "You catch a small bridesmaid instead.",
            "failure": "It goes off your forehead into the punch.",
            "critical_failure": "The sequel is even better than the original, and everyone says so.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Say you're somebody else",
            "description": "A cousin from nowhere",
            "critical_success": "She apologises so sweetly that she buys you a coffee, and you enjoy being nobody for an hour.",
            "success": "She believes you. Freedom.",
            "mild_success": "She half believes you.",
            "mild_failure": "A passer-by says 'No, that's them'.",
            "failure": "You forget your new name.",
            "critical_failure": "She posts your denial next to the clip.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
        },
    ],
}
