# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_pier_dive [daredevils/pier_dive.py]: read_the_sign_out_loud on a win (in 2 to 8 days)
# May book:
#   then_dare_pier_dive [daredevils/then_dare_pier_dive.py]: take_on_every_sign_in_town on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows dare_pier_dive, when "read_the_sign_out_loud" went well.

EVENT = {
    "id": "after_dare_pier_dive",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_pier_dive",
        "option": "read_the_sign_out_loud",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Voice of the Sign",
    "description": "You read the **NO DIVING** sign out loud on the pier, and somebody actually listened. The council has heard. A man with a lanyard would like you to read out some other signs.",
    "options": [
        {
            "label": "Take on every sign in town",
            "description": "Read them with feeling.",
            "critical_success": "Your reading of 'Keep Off The Grass' is so good that people cry. The council gives you a small fee and a bigger badge.",
            "success": "People stop, listen and keep off things. The man with the lanyard is thrilled.",
            "mild_success": "You get through most of the signs, with a sore voice but proud.",
            "mild_failure": "People start doing the opposite of whatever you read, to see what happens.",
            "failure": "You lose your voice at 'Please Clean Up After Your Dog' and finish in mime.",
            "critical_failure": "You read 'Wet Paint' with such drama that you sit in it.",
            "effects": {"social": "+M", "happiness": "+S", "stress": "+S"},
            "failure_effects": {"stress": 20},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_success": {"council": "+1"}},
        },
        {
            "label": "Rewrite the signs",
            "description": "They deserve better.",
            "critical_success": "Your new wording is so good that nobody has dived, dropped litter or fed a gull since.",
            "success": "The council adopts two of your signs. You visit them often.",
            "mild_success": "One sign gets your wording, in very small letters.",
            "mild_failure": "Your signs are too long. People fall off things while reading them.",
            "failure": "A spelling mistake goes up in metal, a foot high.",
            "critical_failure": "Your sign says the opposite of what you meant and the council has to fence off the whole pier.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": 15},
            "checks": {"intelligence": 1},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Say no and go swimming",
            "description": "Use the ladder, obviously.",
            "critical_success": "A perfect swim in warm water, and the man with the lanyard holds your towel.",
            "success": "A lovely swim, taken safely and without any speeches.",
            "mild_success": "A very cold swim. You can still see the lanyard waiting.",
            "mild_failure": "He follows you along the pier, reading signs badly at you.",
            "failure": "Someone has put a new sign on the ladder and you feel you must obey it.",
            "critical_failure": "You get back to find a sign saying 'No Towels', and no towel.",
            "effects": {"health": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
