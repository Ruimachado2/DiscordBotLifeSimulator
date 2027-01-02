# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_driveway_chalk_line [neighbours/driveway_chalk_line.py]: draw_your_own_line_slightly_wider on a loss (in 2 to 8 days)
# May book:
#   then_neighbour_driveway_chalk_line [neighbours/then_neighbour_driveway_chalk_line.py]: draw_a_hopscotch_over_everything on a win (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_driveway_chalk_line, when "draw_your_own_line_slightly_wider" went badly.

EVENT = {
    "id": "after_neighbour_driveway_chalk_line",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_driveway_chalk_line",
        "option": "draw_your_own_line_slightly_wider",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Chalk War",
    "description": "You drew your own line on the driveway you share, and it only **started a chalk war**. This morning the neighbours have arrived with a big box of chalk and a measuring wheel.",
    "options": [
        {
            "label": "Suggest a chalk peace",
            "key": "propose_a_chalk_ceasefire",
            "description": "Buckets of water on both sides.",
            "critical_success": "You wash the drive together, end up laughing and finish with bacon rolls.",
            "success": "Terms are agreed and the chalk goes away.",
            "mild_success": "The peace holds, apart from one cheeky chalk dot.",
            "mild_failure": "They want the ceasefire line measured first.",
            "failure": "They take your bucket as an attack.",
            "critical_failure": "A water fight breaks out and your shoes are ruined.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Check the old house papers",
            "key": "check_the_old_property_deeds",
            "description": "Fight them with paper.",
            "critical_success": "The papers show that a wide strip of the driveway was never given to anyone, and it is yours. They accept it politely.",
            "success": "The paperwork settles it fairly, once and for all.",
            "mild_success": "The papers are unclear but sound important.",
            "mild_failure": "The papers talk about a goat and nothing else.",
            "failure": "You read them the papers for the wrong house.",
            "critical_failure": "The papers show your bin has been on their land for years.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Draw a jumping game over everything",
            "key": "draw_a_hopscotch_over_everything",
            "description": "Nobody can argue with a hopping game.",
            "critical_success": "The whole street queues to play. Your neighbours hop, giggle and forget what the lines were for.",
            "success": "A child starts playing on it at once, and the quarrel goes away.",
            "mild_success": "They frown at it, then hop once when they think you're not looking.",
            "mild_failure": "They correct your numbering.",
            "failure": "You turn your ankle demonstrating.",
            "critical_failure": "They add a rule box in which you may never step.",
            "effects": {"happiness": "+M", "fitness": "+XS"},
            "failure_effects": {"health": -15},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
    ],
}
