# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_neighbour_lawn_contest [neighbours/after_neighbour_lawn_contest.py]: pay_them_in_lettuce on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_neighbour_lawn_contest, when "pay_them_in_lettuce" went well.

EVENT = {
    "id": "then_neighbour_lawn_contest",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_neighbour_lawn_contest",
        "option": "pay_them_in_lettuce",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "adult",
        "senior",
    ],
    "title": "The Snail Workers",
    "description": "The snails accepted your lettuce, and now you have a deal. They're back this evening with **an offer to work for you regularly**.",
    "options": [
        {
            "label": "Hire them for the windows",
            "description": "Slow but thorough",
            "critical_success": "Your windows gleam like never before, and passers-by pay to know who did them.",
            "success": "Clean panes, eventually.",
            "mild_success": "One window done and another by spring.",
            "mild_failure": "They leave trails in a sort of pattern.",
            "failure": "They get in the house.",
            "critical_failure": "They cover every pane so thickly that you pay a man to scrape it off.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Grow them a lettuce bed",
            "description": "Keep the staff happy",
            "critical_success": "The finest lettuces in town, enough for the snails, you and a stall at the gate.",
            "success": "A thriving bed and contented snails.",
            "mild_success": "The lettuces are small but keen.",
            "mild_failure": "The snails eat them before they're up.",
            "failure": "You dig through the water pipe.",
            "critical_failure": "The whole snail population of the county moves in and takes your pots.",
            "effects": {"health": "+S", "happiness": "+S", "fitness": "+XS"},
            "failure_effects": {"stress": 20},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Part on good terms",
            "description": "Thank them and say goodbye",
            "critical_success": "They leave a silver goodbye message across your path, and it's so touching that you feel marvellous all day.",
            "success": "A polite goodbye.",
            "mild_success": "Most of them leave.",
            "mild_failure": "They take some persuading.",
            "failure": "They want a leaving payment in lettuce.",
            "critical_failure": "They go on strike on your front door.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"failure": "-XS"},
        },
    ],
}
