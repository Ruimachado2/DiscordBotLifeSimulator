# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fete_chair_dries_out [village_fete/chair_dries_out.py]: join_the_committee on a win (in 3 to 8 days)
# --- End of story links ---

# Follows joining the fete committee.

EVENT = {
    "id": "fete_first_meeting",
    "stages": ["young_adult", "adult", "senior"],
    "after": {
        "event": "fete_chair_dries_out",
        "option": "join_the_committee",
        "outcome": "win",
        "in_days": [3, 8],
    },
    "once": True,
    "title": "Any Other Business",
    "description": "Your first committee meeting. The first topic is last year's flags. The person in charge looks at you over the notes and says new members usually have a few ideas.",
    "options": [
        {
            "label": "Propose something bold",
            "description": "A second tombola.",
            "critical_success": "Carried by everyone, including a man who has voted no since 1984.",
            "success": "It passes. You feel the power.",
            "mild_success": "It's referred to a smaller committee, with you on it.",
            "mild_failure": "Nobody seconds it. The clock is very loud.",
            "failure": "You suggest throwing away the flags. Everyone gasps.",
            "critical_failure": "You're made to carry out your own idea, alone.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Read the old meeting notes",
            "key": "read_the_old_minutes",
            "description": "Learn how things work here.",
            "critical_success": "On page forty you find some forgotten money, and you're given a share for finding it.",
            "success": "You quote a rule from 1977 and the room falls silent.",
            "mild_success": "You learn a great deal about folding tables.",
            "mild_failure": "You read the wrong year aloud.",
            "failure": "The pages stick together.",
            "critical_failure": "You spill tea on the only copy.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Just eat the biscuits",
            "description": "Somebody has to.",
            "critical_success": "You're so agreeable that they put you in charge of biscuits for life, with a budget.",
            "success": "A peaceful two hours and most of a packet.",
            "mild_success": "You get the plain ones.",
            "mild_failure": "You crunch loudly during the minute of silence for the old tent.",
            "failure": "The person in charge was saving that one.",
            "critical_failure": "You wake up to find you are now the secretary.",
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+S"},
        },
    ],
}
