# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mus_waxworks_dust [museum/waxworks_dust.py]: use_the_leaf_blower on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows mus_waxworks_dust, when "use_the_leaf_blower" went badly.

EVENT = {
    "id": "after_mus_waxworks_dust_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "mus_waxworks_dust",
        "option": "use_the_leaf_blower",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Wigs on the Loose",
    "description": "Your **leaf blower** was not kind to the wax models. The museum manager has not said much, but has left you a box of spare parts, a pot of glue and a note: 'Saturday. Visitors.'",
    "options": [
        {
            "label": "Put them back together",
            "description": "Heads first",
            "critical_success": "They look better than before. Visitors call the blacksmith 'startlingly alive' and the curator slips you a bonus.",
            "success": "Every part goes back where it belongs, or near enough to please.",
            "mild_success": "The milkmaid has a very manly forearm. Nobody minds much.",
            "mild_failure": "A head goes on backwards.",
            "failure": "You glue yourself to a shepherd.",
            "critical_failure": "The whole group collapses in front of a school trip.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Stand in yourself",
            "description": "Hold very still",
            "critical_success": "You're the finest waxwork ever shown. A visitor drops coins at your feet in wonder.",
            "success": "You last all afternoon as a convincing blacksmith.",
            "mild_success": "You manage, apart from one sneeze that delights a child.",
            "mild_failure": "A visitor pokes you and you say 'ow'.",
            "failure": "Your leg hurts suddenly and you hop away from the old scene.",
            "critical_failure": "You topple like the others and take the display rope with you.",
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"fitness": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Call it a new exhibit",
            "description": "'The Great Gale of Long Ago'",
            "critical_success": "Visitors queue to see it and a newspaper calls it brave. The museum manager takes the praise and buys you lunch.",
            "success": "A card explains the chaos and everyone nods solemnly.",
            "mild_success": "Most people accept it. A historian frowns.",
            "mild_failure": "A child asks why the gale left a leaf blower.",
            "failure": "The curator reads your card in silence and removes it.",
            "critical_failure": "A historical society writes a long complaint and you're billed for a proper restorer.",
            "effects": {"social": "+M", "intelligence": "+XS"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "shifty",
            "money_lost": {"critical_failure": -200},
        },
    ],
}
