# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_tech_big_update [gadgets/after_tech_big_update.py]: learn_the_new_layout on a loss (in 2 to 8 days)
#   after_tech_big_update_well [gadgets/after_tech_big_update_well.py]: learn_the_new_layout on a win (in 2 to 8 days)
# --- End of story links ---

# The Update That Moved Everything

EVENT = {
    "id": "tech_big_update",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Update That Moved Everything",
    "description": (
        "Your phone has updated overnight. Every button has moved, the clock is now a hamburger "
        "and it keeps asking how much you're loving it."
    ),
    "options": [
        {
            "label": "Give it five stars",
            "conduct": "shifty",
            "description": "Lie to make it stop.",
            "critical_success": "It's so pleased that it puts everything back the way it was, just for you.",
            "success": "It stops asking. That's all you wanted.",
            "mild_success": "It stops asking until teatime.",
            "mild_failure": "It asks you to say why.",
            "failure": "It knows you're lying and moves things again.",
            "critical_failure": "It sends your five stars to everyone you know, with a very soppy message.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
        {
            "label": "Learn the new layout",
            "description": "Grit your teeth.",
            "critical_success": "You master it so fully that people travel to have you explain it.",
            "success": "By lunch you're swiping like you were born to it.",
            "mild_success": "You find most things. The torch remains missing.",
            "mild_failure": "You've set eleven alarms for four in the morning.",
            "failure": "You accidentally sign up to get a magazine about gravel.",
            "critical_failure": "You ring the emergency services, twice, while looking for the calculator.",
            "money_lost": {"failure": "-XS"},
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Ask someone younger",
            "description": "They always know.",
            "conditions": {"age": {"min": 40}},
            "critical_success": "A nine-year-old fixes it in four seconds and teaches you something that changes your life.",
            "success": "Sorted, with only a small amount of eye rolling.",
            "mild_success": "Sorted, though your text is now enormous.",
            "mild_failure": "They fix it so fast that you learn nothing.",
            "failure": "They set your ringtone to a burp and you can't undo it.",
            "critical_failure": "They film your questions and the video does very well.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
        {
            "label": "Refuse to use it",
            "description": "A matter of principle.",
            "critical_success": "Your protest is heard. The next update is named after your complaint.",
            "success": "A serene day with the phone face down.",
            "mild_success": "You manage to keep refusing until you need the bus times.",
            "mild_failure": "You miss a message about free cake.",
            "failure": "It makes disappointed little beeps all night.",
            "critical_failure": "It updates again out of spite and now speaks only Welsh, beautifully.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+XS", "fitness": "+S"},
        },
    ],
}
