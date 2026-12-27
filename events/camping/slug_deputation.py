# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   camp_boot_treaty [camping/boot_treaty.py]: ask_for_something_in_return on a win (in 5 to 15 days)
# --- End of story links ---

# The Slugs Would Like a Word

EVENT = {
    "id": "camp_slug_deputation",
    "title": "The Slugs Would Like a Word",
    "description": "A very slow delegation has reached your door. It's the slugs. They've heard about the arrangement you made with the frogs and they feel nobody consulted them.",
    "after": {
        "event": "camp_boot_treaty",
        "option": "ask_for_something_in_return",
        "outcome": "win",
        "in_days": [5, 15],
    },
    "once": True,
    "options": [
        {
            "label": "Hear them out",
            "description": "Pull up a chair. This will take a while.",
            "critical_success": "You broker a peace so fair that the frogs send a humbug and the slugs leave your lettuces for life.",
            "success": "A compost heap is agreed. Both sides are satisfied.",
            "mild_success": "They agree to most of it and keep the doorstep.",
            "mild_failure": "You nod off during the second sentence.",
            "failure": "They want the wellies.",
            "critical_failure": "You stand up and, sadly, tread on the chairman.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Show them the paperwork",
            "description": "A treaty is a treaty.",
            "critical_success": "They read every word and concede. It takes all night, and it's strangely soothing.",
            "success": "They can't argue with a wet footprint. They turn round.",
            "mild_success": "They turn round at about the pace you'd expect.",
            "mild_failure": "They ask which frog signed.",
            "failure": "They eat the paperwork.",
            "critical_failure": "They find a loophole and move into your boots.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Shut the door and go to bed",
            "description": "They can't get far.",
            "critical_success": "By morning they've gone home, leaving a silver trail that spells SORRY.",
            "success": "They're gone by breakfast.",
            "mild_success": "They're still coming up the step at noon.",
            "mild_failure": "There's one on your pillow.",
            "failure": "They're all on the window, waiting.",
            "critical_failure": "They got in. Every shoe.",
            "difficulty": "easy",
            "effects": {"health": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
