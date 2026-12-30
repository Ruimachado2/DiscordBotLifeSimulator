# --- Story links (written by writer_tools.story_links: don't edit) ---
# Always books:
#   life_operation_day [life_admin/operation_day.py]: any option (in 3 days)
# --- End of story links ---

# Part one: the letter about your operation.

EVENT = {
    "id": "life_waiting_list",
    "followup": {
        "event": "life_operation_day",
        "in_days": 3,
    },
    "once": True,
    "weight": 0.7,
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Position Four Hundred and Six",
    "description": "The hospital writes. Your small operation, the one for the dodgy knee, is booked. You're four hundred and sixth in the queue.",
    "options": [
        {
            "label": "Wait your turn",
            "description": "Like a good citizen.",
            "critical_success": "Four hundred people are suddenly cured. You're next.",
            "success": "Lots of cancellations. You're nearly there.",
            "mild_success": "It moves. Your knee copes.",
            "mild_failure": "You shuffle forward, wincing.",
            "failure": "The queue goes backwards somehow.",
            "critical_failure": "Your letter is used to prop up a table. You only get your date when somebody moves the table.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-S",
                "happiness": "-S",
            },
        },
        {
            "label": "Ring every morning",
            "description": "Be a nuisance.",
            "critical_success": "The receptionist slots you in out of sheer affection.",
            "success": "You're bumped up a lot.",
            "mild_success": "You're bumped up a little.",
            "mild_failure": "They now know your voice, and sigh.",
            "failure": "The line is engaged until lunch, daily.",
            "critical_failure": "You're marked 'difficult' in red.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Try a home remedy",
            "description": "A cabbage leaf.",
            "critical_success": "You skip. Scientists are baffled.",
            "success": "You walk without thinking about it.",
            "mild_success": "Oddly soothing.",
            "mild_failure": "It does nothing, pleasantly.",
            "failure": "Your knee is now both sore and green.",
            "critical_failure": "The cabbage was off.",
            "effects": {
                "health": "+S",
            },
            "failure_effects": {
                "health": "-S",
            },
            "difficulty": "hard",
        },
    ],
}
