# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_admin_electoral_roll_reminders [bureaucracy/after_admin_electoral_roll_reminders.py]: lend_it_gladly on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_admin_electoral_roll_reminders, when "lend_it_gladly" went well.

EVENT = {
    "id": "then_admin_electoral_roll_reminders",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_admin_electoral_roll_reminders",
        "option": "lend_it_gladly",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Pilgrims to the Please",
    "description": "Your **framed 'Please' letter** went on show at the little town museum, and people love it. They travel to stand in front of it and sigh, and the museum would like your help.",
    "options": [
        {
            "label": "Give a little talk",
            "description": "Tell them how it arrived.",
            "critical_success": "Your talk is so moving that the whole room joins hands. The museum pays you to do it again.",
            "success": "A thoughtful half hour. They ask good questions.",
            "mild_success": "It goes down well with the three people who can hear you.",
            "mild_failure": "You've nothing to say beyond 'it came in the post'.",
            "failure": "A man sobs so loudly you can't go on.",
            "critical_failure": "You lean on the frame and set off every alarm.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Set out a visitors' book",
            "description": "Let them write their own.",
            "critical_success": "The book fills with tender things, and one entry from the clerk who wrote it: 'Thank you.' You glow for days.",
            "success": "People write kind words and you read them all.",
            "mild_success": "Mostly kind words, and a shopping list.",
            "mild_failure": "Someone complains about their council tax in it.",
            "failure": "The pages are full of the word 'please' and it's a bit much.",
            "critical_failure": "The book is taken as an official record and you must index it.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Ask for it back",
            "description": "People have stared at it enough.",
            "critical_success": "The museum gives it back with a hamper and a little plaque for your wall.",
            "success": "It comes home safe. It looks very good above the kettle.",
            "mild_success": "It comes back smelling of museum.",
            "mild_failure": "The people who sigh at it follow it to your house.",
            "failure": "It's returned to the wrong address and takes some finding.",
            "critical_failure": "Carrying it home, you drop it on your own toe.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
