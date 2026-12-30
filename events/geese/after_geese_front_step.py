# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_front_step [geese/front_step.py]: raise_a_point_of_order on a loss (in 2 to 8 days)
# May book:
#   then_geese_front_step [geese/then_geese_front_step.py]: study_the_standing_orders on a win (in 2 to 8 days)
# --- End of story links ---

# Follows geese_front_step, when "raise_a_point_of_order" went badly.

EVENT = {
    "id": "after_geese_front_step",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "geese_front_step",
        "option": "raise_a_point_of_order",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Item Four",
    "description": "Your point of order at the goose committee went very badly. A muddy notice has now arrived: **your conduct is item four** at the next meeting, and you're invited.",
    "options": [
        {
            "label": "Attend and apologise",
            "description": "Humbly, on your feet.",
            "critical_success": "Your apology is so handsome that item four is replaced by a vote of thanks.",
            "success": "The chairgoose taps the gavel and the matter is closed.",
            "mild_success": "Apology accepted, subject to a short telling-off.",
            "mild_failure": "You apologise during item three, which is another offence.",
            "failure": "They want it again with more feeling, and then once more.",
            "critical_failure": "Your apology is adjourned to a further meeting, on your step, weekly.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "critical_failure": {"geese": "-1"},
            },
        },
        {
            "label": "Study the standing orders",
            "description": "Beat them on procedure.",
            "critical_success": "You find that item four was never properly tabled. The whole committee bows.",
            "success": "Your defence is airtight and they strike the item off.",
            "mild_success": "You get the charge reduced to 'being a bit much'.",
            "mild_failure": "The rules are written in footprints and you read them upside down.",
            "failure": "You cite a rule that makes it worse.",
            "critical_failure": "You are found guilty under rules one to twenty, one after another.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {"critical_failure": {"geese": "-2"}},
        },
        {
            "label": "Send your regrets",
            "description": "You can't be tried if you're not there.",
            "critical_success": "Without you, they run out of time and item four is dropped for good.",
            "success": "The meeting drifts on to drains and forgets you.",
            "mild_success": "The item is carried over, quietly.",
            "mild_failure": "They discuss you in your absence, loudly, within earshot.",
            "failure": "They send someone to fetch you.",
            "critical_failure": "You're found guilty of everything, including not turning up.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"geese": "-2"}, "failure": {"geese": "-1"}},
        },
    ],
}
