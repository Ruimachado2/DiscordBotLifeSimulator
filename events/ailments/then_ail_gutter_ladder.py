# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_ail_gutter_ladder [ailments/after_ail_gutter_ladder.py]: up_you_go_again on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_ail_gutter_ladder, when "up_you_go_again" went well.

EVENT = {
    "id": "then_ail_gutter_ladder",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_ail_gutter_ladder",
        "option": "up_you_go_again",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Keeper of the Street Ladder",
    "description": "Since you **got that slipper down off the porch roof**, the street has been talking. Several neighbours give you a proper metal ladder, tied with a ribbon, and the job that goes with it.",
    "options": [
        {
            "label": "Lend the ladder in turns",
            "key": "run_a_lending_rota",
            "description": "A notebook, a pencil and firm rules.",
            "critical_success": "Your list of turns is wonderful. Neighbours who haven't spoken in years swap days and cake.",
            "success": "The ladder goes out and comes back. People are very grateful.",
            "mild_success": "It mostly works, except that nobody writes down Sundays.",
            "mild_failure": "Two people book the same morning and both blame the pencil.",
            "failure": "The ladder vanishes for a week and you're asked about it daily.",
            "critical_failure": "The ladder is found propped against the town hall and you have to explain.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Do the high jobs yourself",
            "description": "One ladder, one expert.",
            "critical_success": "You rescue a frisbee, a hat and a very old newsletter. The cheers are tremendous.",
            "success": "Three jobs, three pots of jam.",
            "mild_success": "You manage two jobs and a wobble.",
            "mild_failure": "You spend the morning holding on and not getting anything down.",
            "failure": "You knock a flowerpot off a sill.",
            "critical_failure": "You go up for a ball and the ladder walks off without you.",
            "effects": {"fitness": "+S", "social": "+S"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
            "conduct": "kind",
        },
        {
            "label": "Paint it and put it on show",
            "description": "It's far too handsome to climb.",
            "critical_success": "Painted gold and hung with bunting, it becomes a local sight. Nobody dares ask for a climb.",
            "success": "It looks splendid by your door.",
            "mild_success": "The paint is a bit streaky but the thought is there.",
            "mild_failure": "A neighbour asks, reasonably, what it's for now.",
            "failure": "The paint never dries and the postman wears it.",
            "critical_failure": "The neighbours take it back, and the ribbon.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
