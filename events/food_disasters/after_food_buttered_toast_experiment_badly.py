# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_buttered_toast_experiment [food_disasters/buttered_toast_experiment.py]: call_it_a_science_experiment on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows food_buttered_toast_experiment, when "call_it_a_science_experiment" went badly.

EVENT = {
    "id": "after_food_buttered_toast_experiment_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_buttered_toast_experiment",
        "option": "call_it_a_science_experiment",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Rival Professor",
    "description": "Your buttered toast experiment proved nothing much, and somebody has noticed. A man in a lab coat he clearly bought for fancy dress claims **he has solved toast**, and invites you to watch him do it at the library.",
    "options": [
        {
            "label": "Heckle from the front row",
            "description": "Question his methods, loudly.",
            "critical_success": "You point out the magnet under the table. The room erupts and you're given his biscuits.",
            "success": "Your questions leave him speechless and buttery.",
            "mild_success": "You make some good points and he makes some back.",
            "mild_failure": "He has an answer for everything, at length.",
            "failure": "The librarian asks you to leave.",
            "critical_failure": "His toast lands butter side up on your head, and he calls it proof.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"social": "-S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Offer to team up",
            "description": "Two bad scientists are better than one.",
            "critical_success": "Together you prove toast lands however it likes, and the paper prints it with both your names.",
            "success": "You share your notes and have a lovely, crumby afternoon.",
            "mild_success": "He agrees, as long as his name goes first.",
            "mild_failure": "He takes your napkin of notes and keeps it.",
            "failure": "You argue over butter versus margarine until closing.",
            "critical_failure": "The joint test covers the reference section in jam and you split the fine.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Catch the toast yourself",
            "description": "Dive in before it lands and end the argument.",
            "critical_success": "You snatch it mid-air, eat it and declare the science settled. Even he applauds.",
            "success": "A clean catch. Nobody can argue with a mouthful.",
            "mild_success": "You catch it butter first. Still counts.",
            "mild_failure": "You miss and get butter up your sleeve.",
            "failure": "You collide with the professor and the toast escapes under a shelf.",
            "critical_failure": "You bring down the whole display of new paperbacks, butter and all.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
