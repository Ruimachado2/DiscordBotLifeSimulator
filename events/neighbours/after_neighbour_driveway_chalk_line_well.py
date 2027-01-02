# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_driveway_chalk_line [neighbours/driveway_chalk_line.py]: draw_your_own_line_slightly_wider on a win (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_driveway_chalk_line, when "draw_your_own_line_slightly_wider" went well.

EVENT = {
    "id": "after_neighbour_driveway_chalk_line_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_driveway_chalk_line",
        "option": "draw_your_own_line_slightly_wider",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Rain Washed It Away",
    "description": "You **drew a wider line** of your own and it went better than these things usually do. Last night it rained, and this morning there is no line at all on the driveway you share.",
    "options": [
        {
            "label": "Draw it fairly",
            "description": "Measure it down the middle",
            "critical_success": "Your neighbour watches you measure, is deeply moved and helps. You share tea on the exact centre.",
            "success": "A fair line, quietly accepted by all.",
            "mild_success": "It's fair, so both of you are slightly annoyed.",
            "mild_failure": "Your tape measure is wrong.",
            "failure": "You measure from the wrong wall and give away half the drive.",
            "critical_failure": "You're painting away when it rains again, into your shoes.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Take your chance",
            "key": "seize_the_moment",
            "description": "A generous new border",
            "critical_success": "They never notice. Your bins have never had such room.",
            "success": "You gain a comfortable foot and keep a straight face.",
            "mild_success": "You gain an inch and lose a little sleep over it.",
            "mild_failure": "They have a photo of the old line.",
            "failure": "They redraw it across your front step.",
            "critical_failure": "They arrive with a man who measures land, and you are sent the bill.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "shifty",
            "money_lost": {"critical_failure": "-M"},
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Leave it blank",
            "description": "A drive with no lines",
            "critical_success": "Both bins settle wherever they please and a great calm descends. A barbecue follows.",
            "success": "Nobody redraws it. Nobody mentions it.",
            "mild_success": "It holds, though you catch each other looking.",
            "mild_failure": "Both of you move your bins an inch each night.",
            "failure": "A car ends up wedged diagonally.",
            "critical_failure": "They draw it at dawn with a ruler, right through your doormat.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
