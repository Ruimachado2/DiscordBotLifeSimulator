# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_infinite_meeting [work/infinite_meeting.py]: say_shall_we_take_this_offline on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows work_infinite_meeting, when "say_shall_we_take_this_offline" went badly.

EVENT = {
    "id": "after_work_infinite_meeting",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "work_infinite_meeting",
        "option": "say_shall_we_take_this_offline",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "Derek Comes Back",
    "description": "**Asking to finish the meeting later** only encouraged Derek. You're buying milk when he appears from behind the cheese with a flip chart under his arm. He has one or two points he wants to go over again.",
    "options": [
        {
            "label": "Hear him out by the dairy",
            "description": "Five minutes. Surely.",
            "critical_success": "He finishes in three minutes, thanks you and insists on paying for your shopping.",
            "success": "Brief, oddly useful and over before the milk warms.",
            "mild_success": "You agree to leave most of it for later.",
            "mild_failure": "The yoghurts expire while he talks.",
            "failure": "The shop shuts with you both inside.",
            "critical_failure": "He books the cheese aisle weekly and you're billed for the melted ice cream.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"health": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Chair him firmly",
            "description": "One item, then out.",
            "critical_success": "You chair so magnificently that shoppers applaud and Derek weeps with respect.",
            "success": "'Any other business? No.' Off you go.",
            "mild_success": "He accepts the time limit, loosely.",
            "mild_failure": "He complains that you've broken the meeting rules.",
            "failure": "He proposes a vote to replace you, and the shoppers back him.",
            "critical_failure": "You bang a leek for order and have to pay for every leek.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Flee down the cereal aisle",
            "description": "Abandon the milk.",
            "critical_success": "You escape so neatly that you win the shop's shopping race by accident.",
            "success": "You lose him at the porridge.",
            "mild_success": "You get away, milkless.",
            "mild_failure": "He cuts you off at the biscuits.",
            "failure": "You slip on the flip chart.",
            "critical_failure": "You bring down a tower of tins, and Derek writes notes on the whole thing while you stack them.",
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
