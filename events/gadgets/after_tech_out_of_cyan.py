# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_out_of_cyan [gadgets/out_of_cyan.py]: copy_it_out_by_hand on a win (in 2 to 8 days)
# May book:
#   then_tech_out_of_cyan [gadgets/then_tech_out_of_cyan.py]: apologise_to_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows tech_out_of_cyan, when "copy_it_out_by_hand" went well.

EVENT = {
    "id": "after_tech_out_of_cyan",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "tech_out_of_cyan",
        "option": "copy_it_out_by_hand",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Printer Is Upset",
    "description": "You wrote your page out by hand and managed without the printer. It has not taken this well. It is now **printing its feelings**, one sheet at a time.",
    "options": [
        {
            "label": "Apologise to it",
            "description": "It only has so much paper.",
            "critical_success": "It forgives you and prints in full colour from then on, cyan or no cyan.",
            "success": "It accepts and settles down with a happy hum.",
            "mild_success": "It stops, after one last page about trust.",
            "mild_failure": "It wants the apology in writing, and typed.",
            "failure": "It prints your apology back with corrections.",
            "critical_failure": "It jams itself on purpose and won't say where.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Show off your handwriting",
            "description": "Start a small side job writing name cards for tables.",
            "critical_success": "Your name cards are admired so much that orders pour in.",
            "success": "You sell a batch to a wedding party and feel artistic.",
            "mild_success": "You earn a few coins and an inky thumb.",
            "mild_failure": "You misspell the bride's aunt.",
            "failure": "You spill the ink over the whole batch and have to replace the card.",
            "critical_failure": "You write 'Table Sick' for 'Table Six', forty times, and refund the lot.",
            "effects": {"intelligence": "+S", "happiness": "+S", "money": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-S", "critical_failure": -120},
        },
        {
            "label": "Unplug it",
            "description": "No more sheets.",
            "critical_success": "Silence. You tidy the whole desk and find a forgotten banknote under it.",
            "success": "It stops at once. Peace at last.",
            "mild_success": "It stops, after the last sheet slides out saying 'fine'.",
            "mild_failure": "It has one more page in it somehow, and it's very hurtful.",
            "failure": "You unplug the lamp instead and stub your toe.",
            "critical_failure": "It prints on, unplugged, until the house is ankle deep in complaints.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "critical_failure_effects": {"stress": 35},
        },
    ],
}
