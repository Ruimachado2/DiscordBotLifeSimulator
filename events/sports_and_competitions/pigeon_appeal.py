# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_pigeon_scandal [sports_and_competitions/pigeon_scandal.py]: accept_the_bribe on a win (in 2 to 6 days)
# May book:
#   pigeon_president [sports_and_competitions/pigeon_president.py]: own_up on a win (in 4 to 10 days)
# --- End of story links ---

# You took the bribe and cleared him.

EVENT = {
    "id": "pigeon_appeal",
    "followup_only": True,
    "once": True,
    "after": {
        "event": "sport_pigeon_scandal",
        "option": "accept_the_bribe",
        "in_days": [2, 6],
        "outcome": "win",
    },
    "title": "The Appeal",
    "description": "The Pigeon Racing Board has reopened the case. They know **somebody was paid** to clear Sir Flapsworth, and they'd like you to chair the inquiry.",
    "options": [
        {
            "label": "Own up",
            "description": "It was you.",
            "critical_success": "The Board is so unused to honesty that they make you President, with expenses.",
            "success": "They're stern, then grateful.",
            "mild_success": "They're stern.",
            "mild_failure": "They fine you.",
            "failure": "You're banned from all lofts.",
            "critical_failure": "It's on local radio, on the hour.",
            "key": "own_up",
            "conduct": "honest",
            "money_lost": {"mild_failure": "-S", "failure": "-M", "critical_failure": "-L"},
            "money_gained": {"critical_success": "+M"},
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
        {
            "label": "Blame a seagull",
            "description": "It can't answer.",
            "critical_success": "The seagull turns out to be guilty of plenty. There's a bounty.",
            "success": "Case closed.",
            "mild_success": "Case more or less closed.",
            "mild_failure": "The seagull has an alibi.",
            "failure": "The seagull sues.",
            "critical_failure": "The seagulls hold you to account, in person, on the pier.",
            "conduct": "shifty",
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
        {
            "label": "Investigate yourself thoroughly",
            "description": "No stone unturned.",
            "critical_success": "You clear your own name so completely that they pay you for the report.",
            "success": "You find you did nothing provably wrong.",
            "mild_success": "You find very little.",
            "mild_failure": "You catch yourself out.",
            "failure": "You contradict yourself in front of them all.",
            "critical_failure": "You sentence yourself, and they accept it.",
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+L"},
            "money_lost": {"critical_failure": "-M"},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
