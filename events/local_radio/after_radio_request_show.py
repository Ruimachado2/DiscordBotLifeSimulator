# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   radio_request_show [local_radio/request_show.py]: dance_to_it_in_the_kitchen on a win (in 2 to 8 days)
# --- End of story links ---

# Follows radio_request_show, when "dance_to_it_in_the_kitchen" went well.

EVENT = {
    "id": "after_radio_request_show",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "radio_request_show",
        "option": "dance_to_it_in_the_kitchen",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "You Still Know What You Did",
    "description": "You danced round the kitchen to your mystery dedication. This Sunday there's another song for you, with a new note: **'Glad you liked it. You still know what you did.'**",
    "options": [
        {
            "label": "Track down the sender",
            "description": "Play detective at Puddle FM",
            "critical_success": "It's someone whose umbrella you once rescued. They just wanted to say thank you, and did it badly. They insist on treating you to lunch.",
            "success": "You solve it: a friendly person who is very bad at writing notes.",
            "mild_success": "You get a description: 'quite tall, or not'.",
            "mild_failure": "You accuse the postman.",
            "failure": "The note was written on the back of your own old shopping list, which only raises questions.",
            "critical_failure": "You accuse the wrong person live on air and have to send flowers.",
            "effects": {"intelligence": "+S", "social": "+M"},
            "failure_effects": {"stress": 20},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Just keep dancing",
            "description": "If they insist",
            "critical_success": "You dance so freely that the whole street joins in. Best Sunday of the year.",
            "success": "Another lovely three minutes. Whatever you did, it was probably worth it.",
            "mild_success": "You dance, but keep one eye on the window.",
            "mild_failure": "You can't find the beat for wondering.",
            "failure": "You slip and fall on the kitchen floor.",
            "critical_failure": "Your grand finish sends the teapot across the kitchen.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Apologise on air, for everything",
            "description": "Leave nothing out.",
            "critical_success": "Your big apology ends three old arguments at once. People bring cake.",
            "success": "A gracious speech. The notes stop.",
            "mild_success": "It's nice, though you still don't know.",
            "mild_failure": "Six people ring to say they don't accept it.",
            "failure": "You apologise for something nobody knew about.",
            "critical_failure": "You confess to the hedge incident. It was Mr Pemberton's hedge.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-2"},
            },
        },
    ],
}
