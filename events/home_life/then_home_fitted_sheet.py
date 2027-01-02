# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_home_fitted_sheet [home_life/after_home_fitted_sheet.py]: open_it_and_face_the_sheet on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_home_fitted_sheet, when "open_it_and_face_the_sheet" went well.

EVENT = {
    "id": "then_home_fitted_sheet",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_home_fitted_sheet",
        "option": "open_it_and_face_the_sheet",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Linen Reformed",
    "description": "You opened the cupboard and got the better of that fitted sheet. Word seems to have spread inside, and now **the duvet covers are queueing up** to be dealt with too.",
    "options": [
        {
            "label": "Sort the whole cupboard",
            "description": "Keep going while you're winning",
            "critical_success": "Every item folds like a dream, and in the back you find some money put away and forgotten.",
            "success": "A neat cupboard with labels. You keep opening it just to look.",
            "mild_success": "Most of it is folded. The pillowcases are still refusing.",
            "mild_failure": "You end up with one very large pile and no floor.",
            "failure": "A duvet cover swallows you up to the knees.",
            "critical_failure": "The shelf gives way and takes your best mug with it.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Donate the spare bedding",
            "description": "Less bedding, less trouble",
            "critical_success": "The charity shop is delighted, the cupboard shuts with one finger and you feel wonderfully light.",
            "success": "A full bag goes off to a good home, and there's room to breathe.",
            "mild_success": "You part with one pillowcase. It's a beginning.",
            "mild_failure": "The bag splits on the pavement.",
            "failure": "You give away the only sheet that fits your bed.",
            "critical_failure": "The sheets find their own way home by teatime, rather muddy.",
            "effects": {"happiness": "+S", "stress": "-S", "social": "+XS"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Build a blanket fort",
            "description": "Give them something to do",
            "critical_success": "It is the finest fort ever raised. You spend the evening inside with toast and have not felt so happy in years.",
            "success": "A cosy fort, a torch and no worries at all.",
            "mild_success": "A small fort, big enough for your top half.",
            "mild_failure": "The roof sags on to your cocoa.",
            "failure": "The whole thing collapses while you're inside.",
            "critical_failure": "You get so tangled that you have to be unpicked by a passing neighbour.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
        },
    ],
}
