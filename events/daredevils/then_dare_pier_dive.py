# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_dare_pier_dive [daredevils/after_dare_pier_dive.py]: take_on_every_sign_in_town on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_dare_pier_dive, when "take_on_every_sign_in_town" went badly.

EVENT = {
    "id": "then_dare_pier_dive",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_dare_pier_dive",
        "option": "take_on_every_sign_in_town",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Understudy",
    "description": "Your **tour of the town's signs** went wrong, and the man with the lanyard has a new plan. He's brought a very shy volunteer and wants you to train them as the next sign reader.",
    "options": [
        {
            "label": "Train them kindly",
            "description": "Start with 'Push'.",
            "critical_success": "Within a week they read 'Beware of the Step' with such grace that people clap. They thank you with a cake.",
            "success": "They grow in confidence by the day.",
            "mild_success": "They manage short signs in a small voice.",
            "mild_failure": "They whisper so softly that a man walks into the sea.",
            "failure": "They lose their nerve and you have to finish.",
            "critical_failure": "They copy your worst habits exactly.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "kind",
        },
        {
            "label": "Teach them to mime",
            "description": "No voice, no trouble.",
            "critical_success": "Their 'No Cycling' is a work of art. The council pays you both for a festival slot.",
            "success": "People understand it, mostly, and love it.",
            "mild_success": "The gestures are clear if you know already.",
            "mild_failure": "They mime 'No Diving' by diving.",
            "failure": "Gulls are alarmed by all the waving.",
            "critical_failure": "The mime is taken as a rude one and you're both told off.",
            "effects": {"intelligence": "+S", "fitness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Tell him to read his own",
            "description": "It's his lanyard.",
            "critical_success": "He tries, discovers he's marvellous at it and never bothers you again. He sends chocolates.",
            "success": "He accepts it, thoughtfully.",
            "mild_success": "He reads one to you on the doorstep.",
            "mild_failure": "He reads them all to you.",
            "failure": "He puts up a new sign outside your window.",
            "critical_failure": "He cries, and the volunteer glares at you.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
