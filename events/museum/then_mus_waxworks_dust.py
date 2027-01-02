# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_mus_waxworks_dust [museum/after_mus_waxworks_dust.py]: take_the_job on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_mus_waxworks_dust, when "take_the_job" went badly.

EVENT = {
    "id": "then_mus_waxworks_dust",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_mus_waxworks_dust",
        "option": "take_the_job",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Summoned About the Dust",
    "description": "The town hall job went badly wrong. The council has invited you to **a meeting about your methods**, and asks you to leave the leaf blower at home.",
    "options": [
        {
            "label": "Turn up and apologise",
            "description": "Best behaviour",
            "critical_success": "You say sorry so nicely that they laugh, forgive everything and offer you the cake left over from the meeting.",
            "success": "They accept it and close the file.",
            "mild_success": "They accept, and open a smaller file.",
            "mild_failure": "You apologise to the wrong committee.",
            "failure": "Dust makes you sneeze all over the meeting notes.",
            "critical_failure": "The portrait is wheeled in, and you laugh.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "standing": {
                "critical_success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Put it right with a cloth",
            "description": "Old-fashioned hard rubbing",
            "critical_success": "You polish the place till it glows. They're so delighted that they pay you after all.",
            "success": "A long, honest shift. All is well.",
            "mild_success": "You get round most of it.",
            "mild_failure": "You polish one banister for an hour.",
            "failure": "Your cloth leaves fluff on everything.",
            "critical_failure": "You wipe the Mayor's signature off an important old paper.",
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Defend the leaf blower",
            "description": "It's the future",
            "critical_success": "Your speech is so exciting that they buy you a bigger one and pay you to clean the bandstand.",
            "success": "They agree to outdoor use only.",
            "mild_success": "They agree to think about it.",
            "mild_failure": "Your drawing of how the air moves convinces nobody.",
            "failure": "They ban you from the building until spring.",
            "critical_failure": "You switch it on to prove a point, and the meeting papers fly everywhere.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"failure": {"council": "-1"}, "critical_failure": {"council": "-1"}},
        },
    ],
}
