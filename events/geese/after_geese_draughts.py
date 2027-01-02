# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_draughts [geese/draughts.py]: play_your_best on a win (in 2 to 8 days)
# --- End of story links ---

# Follows geese_draughts, when "play_your_best" went well.

EVENT = {
    "id": "after_geese_draughts",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "geese_draughts",
        "option": "play_your_best",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Return Match",
    "description": "You **did very well against the old goose** at draughts. Nobody is supposed to do that. This morning the stone board has been carried to your doorstep, and a crowd has come with it.",
    "options": [
        {
            "label": "Play to win",
            "description": "No mercy at the board.",
            "critical_success": "A stunning victory. The old goose pushes a small purse across the board and bows low.",
            "success": "You win, cleanly, and the crowd murmurs your praise.",
            "mild_success": "A long draw. Honour all round.",
            "mild_failure": "You're beaten in a move nobody saw.",
            "failure": "You lose so fast that the crowd wonders if you were ever any good.",
            "critical_failure": "You move twice by mistake, and every beak in the garden sees.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15, "social": "-XS"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Let the goose win",
            "description": "Tactfully. Very tactfully.",
            "critical_success": "You lose so artfully that the goose is radiant, and the whole flock regards you fondly.",
            "success": "You lose politely, and nobody suspects.",
            "mild_success": "The goose looks at you, then accepts it.",
            "mild_failure": "It takes real effort to lose, and it shows.",
            "failure": "The goose refuses to make a move until you try.",
            "critical_failure": "You're caught losing on purpose, which is the worst insult of all.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "shifty",
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Offer to teach the crowd",
            "description": "One at a time, please.",
            "critical_success": "By dusk there's a draughts club, and you're its honoured first member.",
            "success": "A cheerful afternoon of lessons.",
            "mild_success": "Three geese learn. Fifty watch.",
            "mild_failure": "They eat the pieces.",
            "failure": "Your pupils gang up on you.",
            "critical_failure": "The old goose thinks you're saying it can't teach, and leaves without the board.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "critical_failure": {"geese": "-1"},
            },
        },
    ],
}
