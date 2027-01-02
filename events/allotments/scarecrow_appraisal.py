# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   allot_scarecrow_memo [allotments/scarecrow_memo.py]: accept_the_post on a win (in 4 to 10 days)
# --- End of story links ---

# Follows taking the post as the scarecrow's assistant.

EVENT = {
    "id": "allot_scarecrow_appraisal",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Your Annual Appraisal",
    "description": "The scarecrow you work for has put a date in the diary. It is today. There's an upturned bucket for you to sit on, and a crow to take notes.",
    "after": {
        "event": "allot_scarecrow_memo",
        "option": "accept_the_post",
        "outcome": "win",
        "in_days": [4, 10],
    },
    "once": True,
    "options": [
        {
            "label": "Ask for a rise",
            "description": "You've worked hard with that clipboard.",
            "critical_success": "A long rustle, then a yes. You are paid in cash that was somewhere in its stuffing, and a lot of it.",
            "success": "Granted. A few coins and a runner bean.",
            "mild_success": "You get a better bucket.",
            "mild_failure": "It will take it up with the crow.",
            "failure": "Your request for more pay is filed under P, for peas.",
            "critical_failure": "You argue so badly that you now only work every other Monday morning.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Nod at everything",
            "description": "It has worked so far.",
            "critical_success": "Outstanding in every column. It is the best report the crow has ever taken.",
            "success": "You nod very well. You keep your job.",
            "mild_success": "Satisfactory, with a note about your posture.",
            "mild_failure": "You nod at a question that needed words.",
            "failure": "You agree that you've been lazy.",
            "critical_failure": "You nod off. The crow writes it all down.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Hand in your notice",
            "description": "To a sack of straw.",
            "critical_success": "It is so sorry to lose you that the growers give you a leaving hamper and a speech.",
            "success": "You shake its glove and walk out a free person.",
            "mild_success": "It accepts, once you've worked until the leeks are in.",
            "mild_failure": "Your notice blows away and you have to say it all again.",
            "failure": "It refuses to read it.",
            "critical_failure": "The crow reads your notice aloud at the committee, with voices.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
