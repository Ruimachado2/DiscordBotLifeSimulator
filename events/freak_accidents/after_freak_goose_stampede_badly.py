# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_goose_stampede [freak_accidents/goose_stampede.py]: become_the_goose on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows freak_goose_stampede, when "become_the_goose" went badly.

EVENT = {
    "id": "after_freak_goose_stampede_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_goose_stampede",
        "option": "become_the_goose",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Do the Honk",
    "description": "Your attempt to become a goose at the duck pond is the talk of the town. The host of the Friday talent night has heard the story and listed you as **'the goose impression you won't believe'**.",
    "options": [
        {
            "label": "Do the impression",
            "description": "Give the people what they want.",
            "critical_success": "You're so good that a goose at the back stands up to clap. You win the prize money.",
            "success": "A proper laugh and a free drink.",
            "mild_success": "Polite clapping and one honk.",
            "mild_failure": "It sounds like a bicycle horn.",
            "failure": "The geese in the audience walk out.",
            "critical_failure": "Forty geese answer your one honk, and the hall is never the same.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "standing": {
                "critical_success": {"geese": "+1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Do a duck instead",
            "description": "Surely nobody can object to a duck.",
            "critical_success": "Your duck is a triumph and the geese find it extremely funny, which is high praise.",
            "success": "A safe, well-liked quack.",
            "mild_success": "It passes for a duck with a cold.",
            "mild_failure": "The crowd came for goose and tells you so.",
            "failure": "Your duck sounds goose enough to cause offence.",
            "critical_failure": "You've insulted both ducks and geese in a single quack.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_success": {"geese": "+1"}, "critical_failure": {"geese": "-1"}},
        },
        {
            "label": "Explain that it's over",
            "description": "Take the microphone and say you're done with it.",
            "critical_success": "Your dignified speech moves the room, and the geese send a jar of pondweed chutney in respect.",
            "success": "Everyone accepts it and the juggler goes on early.",
            "mild_success": "There's a mild groan.",
            "mild_failure": "Someone shouts 'honk' until you leave.",
            "failure": "You honk by accident mid-sentence.",
            "critical_failure": "The crowd chants until you do it, and you do it badly.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "standing": {"critical_success": {"geese": "+1"}},
        },
    ],
}
