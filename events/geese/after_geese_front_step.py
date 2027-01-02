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
    "description": "When you spoke up about the rules at the goose committee, it went very badly. A muddy notice has now arrived: **your behaviour is item four** on the list for the next meeting, and you're invited.",
    "options": [
        {
            "label": "Attend and apologise",
            "description": "Humbly, on your feet.",
            "critical_success": "Your apology is so good that item four is replaced by a vote to thank you.",
            "success": "The goose in charge bangs the little hammer and it's all over.",
            "mild_success": "Apology accepted, subject to a short telling-off.",
            "mild_failure": "You apologise during item three, which is another offence.",
            "failure": "They want it again with more feeling, and then once more.",
            "critical_failure": "Your apology is moved to more meetings, held on your doorstep every week.",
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
            "label": "Study the meeting rules",
            "key": "study_the_standing_orders",
            "description": "Beat them at their own rules.",
            "critical_success": "You find that item four was never added to the list properly. All the geese on the committee bow.",
            "success": "Your defence is perfect and they cross the item off.",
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
            "mild_success": "The item is quietly moved to the next meeting.",
            "mild_failure": "They discuss you in your absence, loudly, within earshot.",
            "failure": "They send someone to fetch you.",
            "critical_failure": "You're found guilty of everything, including not turning up.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"geese": "-2"}, "failure": {"geese": "-1"}},
        },
    ],
}
