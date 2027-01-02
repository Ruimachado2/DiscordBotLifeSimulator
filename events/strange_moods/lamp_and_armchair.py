# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   strange_mood_madness [strange_moods/madness.py]: embrace_the_madness on a win (in 15 to 45 days)
# --- End of story links ---

# The armchair still wants a chat, weeks after the madness (strange_mood_madness).

EVENT = {
    "id": "strange_mood_armchair_letter",
    "once": True,
    "after": {
        "event": "strange_mood_madness",
        "option": "embrace_the_madness",
        "outcome": "win",
        "in_days": [15, 45],
    },
    "title": "The Armchair Would Like a Word",
    "description": "Things have been normal for weeks. Then, as you pass, the armchair creaks in a very particular way.\n\nYou don't talk to the furniture any more. The furniture, it seems, hasn't been told.",
    "options": [
        {
            "label": "Sit down and catch up",
            "description": "One cup of tea. Just like the old days.",
            "critical_success": "A warm, sensible half hour. It tells you where the spare key went, and it's right.",
            "success": "You sit, it creaks, and you feel oddly looked after.",
            "mild_success": "It's just a chair today. A comfortable one.",
            "mild_failure": "You find yourself asking how the footstool is.",
            "failure": "Your visitor walks in while you're mid-sentence.",
            "critical_failure": "Two hours later the sofa joins in, and you have to open a window and tell yourself to stop.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Explain that it's over",
            "description": "Kindly. It's been good to you.",
            "critical_success": "It takes it beautifully and gives you the fifty pence it has been keeping.",
            "success": "A last long creak, and then it's a chair.",
            "mild_success": "It sulks, and pokes you with a spring.",
            "mild_failure": "You talk for three hours about why you no longer talk.",
            "failure": "It tips you forward every time you sit, for a week.",
            "critical_failure": "You cry into a cushion, which starts the whole thing again with the cushion.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Leave it on the pavement",
            "description": "End it for good.",
            "critical_success": "A student takes it away, thrilled. You feel light.",
            "success": "It's gone by lunch. You sit on a kitchen chair, which says nothing.",
            "mild_success": "It's still there a week later, looking at the window.",
            "mild_failure": "You bring it back in at midnight because of the rain.",
            "failure": "The neighbours ask why you've been waving at it.",
            "critical_failure": "It comes back. Nobody will admit to carrying it.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
