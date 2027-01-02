# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   thrift_fifty_p_records [charity_shop/fifty_p_records.py]: buy_the_warm_one on extreme failure (next day)
# --- End of story links ---

# Follows the recording of tomorrow's complaint.

EVENT = {
    "id": "thrift_tomorrows_complaint",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "thrift_fifty_p_records",
        "option": "buy_the_warm_one",
        "outcome": "critical_failure",
        "in_days": 1,
    },
    "once": True,
    "title": "Today's Complaint",
    "description": "The warm record played you complaining, from tomorrow. Now it is tomorrow. You can feel the complaint coming, and you know every word.",
    "options": [
        {
            "label": "Refuse to say it",
            "description": "Not one word of it.",
            "critical_success": "You hold it in all day. The record cracks neatly in two and you feel wonderful.",
            "success": "You make it to bedtime without a single grumble.",
            "mild_success": "You mutter the first half.",
            "mild_failure": "You say it in a funny voice, which still counts.",
            "failure": "A stubbed toe at teatime, and out it all comes, word for word.",
            "critical_failure": "You complain about not being allowed to complain, and the record joins in.",
            "effects": {"happiness": "+M"},
            "checks": {"happiness": 1, "stress": -1},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Say it, but better",
            "description": "Practised, with hand movements.",
            "critical_success": "It's so well delivered that someone nearby pays you to complain about their parking.",
            "success": "A wonderful complaint. You feel lighter.",
            "mild_success": "Much the same as the recording, only louder.",
            "mild_failure": "You get the order wrong and have to start again.",
            "failure": "Somebody records it, so now there are two.",
            "critical_failure": "You complain for so long that the record melts, as if it feels sorry.",
            "effects": {"stress": "-M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Take it back to the box",
            "description": "Fifty pence, no questions.",
            "critical_success": "The box takes it back and there's a crisp note where it sat.",
            "success": "You slip it between the pan pipes and walk away.",
            "mild_success": "It goes back, humming.",
            "mild_failure": "Someone else buys it while you watch and plays it at once.",
            "failure": "It's in your bag when you get home.",
            "critical_failure": "It's in your bag, and it has a new track about the box.",
            "effects": {"stress": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
