# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_tech_face_down [gadgets/after_tech_face_down.py]: open_it_at_once on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_tech_face_down, when "open_it_at_once" went badly.

EVENT = {
    "id": "then_tech_face_down",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_tech_face_down",
        "option": "open_it_at_once",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Return to Sender",
    "description": "Your **prompt opening of that brown envelope** did not pay off. A second one has arrived, fatter, asking you to 'confirm in person' at a little office above the shoe shop.",
    "options": [
        {
            "label": "Go in person",
            "description": "Take the whole lot with you.",
            "critical_success": "The clerk is delighted to see a human, clears everything and finds you a refund in the drawer.",
            "success": "Sorted at the counter in ten minutes flat.",
            "mild_success": "Sorted, after a long wait on a short stool.",
            "mild_failure": "The clerk has gone to lunch.",
            "failure": "You've brought the wrong envelope.",
            "critical_failure": "You leave with more forms than you arrived with, and a charge for two of them.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Ring them up",
            "description": "Hold the line.",
            "critical_success": "Someone answers at once, apologises and sends flowers.",
            "success": "A short call, and it's cleared up.",
            "mild_success": "Twenty minutes of music and a mostly useful answer.",
            "mild_failure": "You're passed round in a circle.",
            "failure": "The line drops just as they find your name.",
            "critical_failure": "You're still on hold at bedtime and the tune lives in your head.",
            "effects": {"stress": "-S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Send it back unopened",
            "description": "Not known at this address.",
            "critical_success": "They take your word for it, shut the file and never trouble you again.",
            "success": "It goes back and nothing follows.",
            "mild_success": "It goes back, and only a postcard follows.",
            "mild_failure": "It comes straight back with a sticker on.",
            "failure": "The postman points out your name on it.",
            "critical_failure": "A polite cousin of the debt collectors arrives to check who lives here, and there's a fee.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_lost": {"critical_failure": -110},
        },
    ],
}
