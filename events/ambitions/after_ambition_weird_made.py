# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ambition_weird_made [ambitions/fulfilled_weird.py]: make_something_up on a win (in 2 to 8 days)
# --- End of story links ---

# Follows ambition_weird_made, when "make_something_up" went well.

EVENT = {
    "id": "after_ambition_weird_made",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "ambition_weird_made",
        "option": "make_something_up",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["fulfilled_weird"]},
    "title": "Your Famous Method",
    "description": "You made something up about the humming in the launderette, and people paid you for it. Now someone has written it down as **your Method**, and there's a class of six waiting to learn it.",
    "options": [
        {
            "label": "Teach the class",
            "description": "Make up some more, with confidence.",
            "critical_success": "They adore it, pay in advance for next term, and one of them swears it cured her boiler.",
            "success": "A lively hour. They pay at the door and hum all the way home.",
            "mild_success": "Half of them stay, and half of them pay.",
            "mild_failure": "Someone takes notes and finds you contradicting yourself on page one.",
            "failure": "The Method is tried on a toaster, which is offended.",
            "critical_failure": "All six hum at once and something answers from the drains.",
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "shifty",
        },
        {
            "label": "Confess it's nonsense",
            "description": "Before somebody gets hurt.",
            "critical_success": "They say that's exactly what a true master would say, then accept the truth, and buy you lunch.",
            "success": "They're a bit deflated, but grateful. You sleep soundly.",
            "mild_success": "Four believe you. Two think it's lesson one.",
            "mild_failure": "They want their money back for the original nonsense.",
            "failure": "They feel silly and tell everyone it was your fault they did.",
            "critical_failure": "The launderette hums loudly in disagreement.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "honest",
            "money_lost": {"mild_failure": "-S"},
        },
        {
            "label": "Look into it properly",
            "description": "What if you were right?",
            "critical_success": "You find the pattern, write it up and the library pays for a copy. It made sense all along.",
            "success": "A good week of reading. You understand a little more, and that's rare.",
            "mild_success": "You learn a lot about plumbing.",
            "mild_failure": "You read until your eyes cross.",
            "failure": "The library books hum back at you.",
            "critical_failure": "You prove your Method correct and wrong at the same time and have to lie down.",
            "effects": {"intelligence": "+L"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
