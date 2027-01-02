# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   town_dimmock_biscuits [townsfolk/dimmock_biscuits.py]: put_the_kettle_on on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows town_dimmock_biscuits, when "put_the_kettle_on" went badly.

EVENT = {
    "id": "after_town_dimmock_biscuits_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "town_dimmock_biscuits",
        "option": "put_the_kettle_on",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Please Sign Here",
    "description": "**Inspector Dimmock** has written up that visit of his in his notebook, all nineteen pages. He's back on your step, asking you to sign it as a true record.\n\nHe's brought the same tin. It's emptier.",
    "options": [
        {
            "label": "Read it all first",
            "description": "Never sign without reading.",
            "critical_success": "You spot that he's recorded owing you for the milk, and several other things. He settles up on the spot.",
            "success": "You fix two errors and he's genuinely impressed.",
            "mild_success": "You get to page six and take his word for the rest.",
            "mild_failure": "Page nine says you seemed nervous about biscuits.",
            "failure": "You query one line and he starts the whole thing again.",
            "critical_failure": "By the end you've somehow confessed to the biscuits in writing, and there's a small fine.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Just sign it",
            "description": "Get him off the step.",
            "critical_success": "He's so touched by your trust that he leaves you the tin, and under the paper is the reward money he forgot to claim.",
            "success": "He beams, thanks you and goes.",
            "mild_success": "He goes, after one more biscuit.",
            "mild_failure": "You've signed up to another visit next week.",
            "failure": "You signed on the biscuit. It all has to be redone.",
            "critical_failure": "The page you signed was his lost property list, and you're now responsible for a tuba.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Add your own account",
            "description": "Your side, with feeling.",
            "critical_success": "Your version is so vivid that he reads it at the station, where they laugh till they cry. You're a hit.",
            "success": "He staples it in with care.",
            "mild_success": "He staples it in upside down.",
            "mild_failure": "He has follow-up questions, and needs tea to ask them.",
            "failure": "He takes your account as a new case and opens it at once.",
            "critical_failure": "Your jokes are taken literally, and you spend the afternoon explaining them.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
    ],
}
