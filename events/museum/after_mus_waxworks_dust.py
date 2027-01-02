# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mus_waxworks_dust [museum/waxworks_dust.py]: use_the_leaf_blower on a win (in 2 to 8 days)
# May book:
#   then_mus_waxworks_dust [museum/then_mus_waxworks_dust.py]: take_the_job on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows mus_waxworks_dust, when "use_the_leaf_blower" went well.

EVENT = {
    "id": "after_mus_waxworks_dust",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "mus_waxworks_dust",
        "option": "use_the_leaf_blower",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Leaf Blower Method",
    "description": "Somehow, cleaning the wax models with a **leaf blower** counted as a success, and people have heard about it. The town hall would like you to clean its statues, big hanging lights and Mayor's portrait next.",
    "options": [
        {
            "label": "Take the job",
            "description": "Charge by the blast.",
            "critical_success": "The town hall has not sparkled like this in a century, and they pay you extra on the spot.",
            "success": "A clean hall and a fair fee.",
            "mild_success": "Clean enough. They pay most of it.",
            "mild_failure": "A year of paperwork flies into the air.",
            "failure": "A hanging light swings and drops a piece at your feet.",
            "critical_failure": "The portrait goes out of the window, and you pay for the frame.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+M", "mild_success": "+S"},
            "money_lost": {"critical_failure": -150},
            "standing": {
                "critical_success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Offer lessons instead",
            "description": "Pass on the art.",
            "critical_success": "Your class of six becomes the county's first leaf blower dusting society, and you are its president.",
            "success": "Your pupils leave delighted.",
            "mild_success": "Two turn up and one brings a hairdryer.",
            "mild_failure": "Somebody blows your notes into the canal.",
            "failure": "The whole class turns their leaf blowers on you.",
            "critical_failure": "All six start at once and the windows come out. You're paying for the glass.",
            "effects": {"social": "+M"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": -180},
        },
        {
            "label": "Say you've gone back to feather dusters",
            "description": "Leave them wanting more.",
            "critical_success": "The committee calls it admirable restraint and sends you a hamper.",
            "success": "They accept it, a little wistfully.",
            "mild_success": "They ask again, then give up.",
            "mild_failure": "They send the portrait to your house anyway.",
            "failure": "They borrow your leaf blower and do not return it.",
            "critical_failure": "They do it themselves, badly, and tell everyone those were your instructions.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S"},
        },
    ],
}
