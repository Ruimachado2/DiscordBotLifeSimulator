# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   play_stage_ghost [amateur_dramatics/stage_ghost.py]: leave_mints_and_go on a win (in 4 to 12 days)
# --- End of story links ---

# The Mints Have Run Out

EVENT = {
    "id": "play_mints_run_out",
    "title": "The Mints Have Run Out",
    "description": "A note is pinned to the lighting box in careful capitals: MINTS. Underneath, smaller: YOU STARTED THIS. The spotlight finds you as you read it.",
    "after": {
        "event": "play_stage_ghost",
        "option": "leave_mints_and_go",
        "outcome": "win",
        "in_days": [4, 12],
    },
    "once": True,
    "options": [
        {
            "label": "Bring the good mints",
            "description": "In the little tin.",
            "critical_success": "You're lit like a film star for the rest of the season, and the director can't work out why.",
            "success": "A soft warm glow follows you. Fair trade.",
            "mild_success": "Accepted, with a slight flicker.",
            "mild_failure": "Somebody else takes the tin first.",
            "failure": "They're the chewy kind. The light turns a sulky blue.",
            "critical_failure": "Every bulb goes out in turn, ending with the one over you, which falls.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+XS"},
            "money_lost": {"mild_success": "-XS", "mild_failure": "-XS", "failure": "-XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Start a mint rota",
            "description": "Share the burden.",
            "critical_success": "The whole cast signs up, and the lighting wins the society a county prize.",
            "success": "A tidy rota. The box is content.",
            "mild_success": "Three people sign up, two of them you.",
            "mild_failure": "Gerry eats the mints on the way up.",
            "failure": "The rota causes a row and the box takes sides.",
            "critical_failure": "The cast blame you, and so, pointedly, does the spotlight.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
        },
        {
            "label": "Pin up a polite no",
            "description": "You're not made of mints.",
            "critical_success": "The note comes down, and a new one goes up: FAIR ENOUGH, with a coin taped to it.",
            "success": "Silence from the box. The lights behave.",
            "mild_success": "The light dims a touch, on you only.",
            "mild_failure": "A new note: WELL.",
            "failure": "You play the next scene in the dark.",
            "critical_failure": "The spotlight comes home with you and waits.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}
