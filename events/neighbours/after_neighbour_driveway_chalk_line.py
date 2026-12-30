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
    "description": "You drew your own line on the shared driveway, and it only **started a chalk war**. This morning the neighbours have arrived with a box of industrial chalk and a measuring wheel.",
    "options": [
        {
            "label": "Propose a chalk ceasefire",
            "description": "Buckets of water on both sides.",
            "critical_success": "You wash the drive together, end up laughing and finish with bacon rolls.",
            "success": "Terms are agreed and the chalk goes away.",
            "mild_success": "A ceasefire holds, with one defiant dot.",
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
            "label": "Check the old property deeds",
            "description": "Fight them with paper.",
            "critical_success": "The deeds show the whole drive has a generous strip nobody claimed, and it's yours. They concede gracefully.",
            "success": "The paperwork settles it fairly, once and for all.",
            "mild_success": "The deeds are vague but sound impressive.",
            "mild_failure": "The deeds mention a goat and nothing else.",
            "failure": "You read them the wrong house's deeds.",
            "critical_failure": "The deeds show your bin has been trespassing for years.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Draw a hopscotch over everything",
            "description": "You can't argue with hopscotch.",
            "critical_success": "The whole street queues to play. Your neighbours hop, giggle and forget what the lines were for.",
            "success": "A child uses it at once, and the feud deflates.",
            "mild_success": "They frown at it, then hop once when they think you're not looking.",
            "mild_failure": "They correct your numbering.",
            "failure": "You turn your ankle demonstrating.",
            "critical_failure": "They add a rule box in which you may never step.",
            "effects": {"happiness": "+M", "fitness": "+XS"},
            "failure_effects": {"health": "-S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
    ],
}
