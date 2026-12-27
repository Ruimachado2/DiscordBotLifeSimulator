# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   bus_gutter_man [public_transport/gutter_man.py]: go_and_look_at_them on a big win (in 4 to 12 days)
# --- End of story links ---

# Gutters, By Appointment

EVENT = {
    "id": "bus_gutter_queue",
    "after": {
        "event": "bus_gutter_man",
        "option": "go_and_look_at_them",
        "outcome": "big_win",
        "in_days": [4, 12],
    },
    "once": True,
    "title": "Gutters, By Appointment",
    "description": "Word has got round about the tennis ball from 1987, or the job you did finding "
    "it. There are four people at your door, each holding a photograph of their own "
    "gutter.",
    "options": [
        {
            "label": "Do the whole street",
            "description": "Ladder out.",
            "critical_success": "You find a lost ring, a kite and a full packet of biscuits. The "
            "street pays handsomely.",
            "success": "Four gutters, four happy customers, a tidy sum.",
            "mild_success": "You do three and a half.",
            "mild_failure": "It rains while you're up there.",
            "failure": "A nest, an angry pigeon and no tip.",
            "critical_failure": "Down comes a length of gutter and somebody's aerial, and the "
            "bill is yours.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"money": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Run a gutter clinic",
            "description": "Photographs only.",
            "critical_success": "Your diagnoses are so sharp that they start a fund to keep you "
            "in biscuits and pocket money.",
            "success": "You solve all four from the sofa. They leave happy.",
            "mild_success": "It's the leaves. It's always the leaves.",
            "mild_failure": "One photograph is upside down and you advise accordingly.",
            "failure": "They disagree with you, together.",
            "critical_failure": "One of the photographs was a fence. Feelings are hurt.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "social": "+M"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Say you only did the one",
            "description": "Quit at the top.",
            "critical_success": "They're so moved by a retiring legend that they bring you a cake.",
            "success": "They take it well and compare gutters with each other.",
            "mild_success": "They leave the photographs, just in case.",
            "mild_failure": "One of them stays for tea, and then supper.",
            "failure": "They say you've got above yourself.",
            "critical_failure": "A fifth arrives, with a megaphone.",
            "effects": {"stress": "-M"},
            "difficulty": "easy",
        },
    ],
}
