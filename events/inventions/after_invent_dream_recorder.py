# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   invent_dream_recorder [inventions/dream_recorder.py]: watch_it_alone_first on a win (in 2 to 8 days)
# --- End of story links ---

# Follows invent_dream_recorder, when "watch_it_alone_first" went well.

EVENT = {
    "id": "after_invent_dream_recorder",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "invent_dream_recorder",
        "option": "watch_it_alone_first",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "adult",
        "senior",
    ],
    "title": "Tape Two: The Sequel",
    "description": "Watching your own dream on tape was a pleasure, so you wore the helmet again. This morning the new tape is labelled, in your sleeping handwriting, **'PART TWO. INVITE PEOPLE.'**",
    "options": [
        {
            "label": "Host a viewing night",
            "description": "Do as the label says",
            "critical_success": "It's a triumph with a musical number. Your guests leave a generous collection in the teapot.",
            "success": "Everyone enjoys it. There are crisps.",
            "mild_success": "They like it, though one of them nods off and is recorded on top.",
            "mild_failure": "It's forty minutes of you looking for a shoe.",
            "failure": "Your dream is rather rude about one of the guests.",
            "critical_failure": "Your dream shows Mr Pemberton in a tutu. Mr Pemberton is on the sofa.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "standing": {"critical_failure": {"neighbours": "-2"}, "failure": {"neighbours": "-1"}},
        },
        {
            "label": "Study it for clues",
            "description": "Notepad, pause button, magnifying glass",
            "critical_success": "You work out three things you've been worrying about and solve the lot before breakfast.",
            "success": "A few useful insights and a sense of calm.",
            "mild_success": "You learn that you think about cheese a great deal.",
            "mild_failure": "You pause it so often that the tape stretches.",
            "failure": "Every clue points to a clue you can't find.",
            "critical_failure": "You watch yourself watching it on the tape, and have to lie down.",
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Record over it",
            "description": "Some things are better as a cookery show",
            "critical_success": "You tape over it with a cake programme and sleep soundly ever after.",
            "success": "Gone. You feel lighter.",
            "mild_success": "Mostly gone. A bit at the end still has a teapot in it.",
            "mild_failure": "The cake programme now stars your dream.",
            "failure": "The machine eats the tape and needs mending.",
            "critical_failure": "You've recorded over a wedding video that belonged to someone at the parish hall.",
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
