# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_welly_wanging [sports_and_competitions/welly_wanging.py]: go_for_the_record on a big win (in 3 to 12 days)
# --- End of story links ---

# The Record Holder

EVENT = {
    "id": "sport_welly_1987",
    "stages": ["teen", "young_adult", "adult"],
    "once": True,
    "title": "The Man From 1987",
    "description": "A small, weathered man in a single wellington is at your gate. He held the village welly-wanging record from 1987 until you came along. He has brought the other one.",
    "followup_only": True,
    "after": {
        "event": "sport_welly_wanging",
        "option": "go_for_the_record",
        "outcome": "big_win",
        "in_days": [3, 12],
    },
    "options": [
        {
            "label": "Challenge him to a throw",
            "key": "wang_off_against_him",
            "description": "For the honour of the fete.",
            "critical_success": "You beat your own mark by a yard. He removes his remaining welly and lays it at your feet.",
            "success": "You hold the record. He shakes your hand and at last goes home with two bare feet.",
            "mild_success": "A near thing. He calls it a draw and you let him.",
            "mild_failure": "He beats you by the length of a welly.",
            "failure": "He throws it so far that neither of you can find it.",
            "critical_failure": "Your throw goes through his nephew's cucumber frame, and you're asked to pay to put it right.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Ask him to teach you the old way",
            "description": "Before it is lost.",
            "critical_success": "The secret is in the little finger. He cries as he passes it on and you feel enormously wise.",
            "success": "A happy afternoon of wrist work and long stories about 1987.",
            "mild_success": "You learn the grip and most of a story.",
            "mild_failure": "The story of 1987 takes until dark and contains no throwing.",
            "failure": "He decides your wrist is not good enough.",
            "critical_failure": "The lesson ends with a welly on the roof and him on your sofa overnight.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Give him the record back",
            "conduct": "kind",
            "description": "It means more to him.",
            "critical_success": "He is so moved he gives you the welly, the rosette and a family recipe.",
            "success": "You write his name back on the board. It's the nicest thing to happen to him since 1987.",
            "mild_success": "He accepts, a bit suspiciously.",
            "mild_failure": "He refuses charity and takes it anyway.",
            "failure": "He is deeply insulted and tells the clipboard lady.",
            "critical_failure": "He challenges you to a welly duel every Sunday for giving up.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
