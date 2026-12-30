# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   election_the_nomination [election/the_nomination.py]: ignore_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows election_the_nomination, when "ignore_it" went badly.

EVENT = {
    "id": "after_election_the_nomination",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "election_the_nomination",
        "option": "ignore_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "adult",
        "senior",
    ],
    "title": "The Goat Knows You Didn't Care",
    "description": "You tried to **ignore the council election**, and the goat would not let you. Councillor Bramble's office has now sent a survey asking how you're enjoying local democracy. The corner has been chewed.",
    "options": [
        {
            "label": "Fill it in honestly",
            "description": "There's a box marked 'other'.",
            "critical_success": "Your answers are so sharp that the clerk acts on them, and your road gets a new streetlamp with your name on the file.",
            "success": "The council thanks you for your frankness.",
            "mild_success": "Your survey arrives, mostly intact.",
            "mild_failure": "You're sent a longer survey.",
            "failure": "The goat eats your reply and marks you 'satisfied'.",
            "critical_failure": "Your comments are read aloud at a meeting you then have to attend.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "standing": {
                "critical_success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Visit the goat",
            "description": "Take a carrot, just in case.",
            "critical_success": "You and the goat reach an understanding. The bleating stops, and you're given an old parking permit worth real money.",
            "success": "It accepts the carrot and leaves you be.",
            "mild_success": "It eats the carrot, then your shoelace.",
            "mild_failure": "The goat isn't in. It's never in.",
            "failure": "The goat eats your hat in front of the clerk.",
            "critical_failure": "You lean on the desk and the goat charges you for it, in the strictest sense: there's a form and a fee.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Carry on ignoring it",
            "description": "Harder, this time.",
            "critical_success": "Your ignoring is so complete that the goat loses interest and moves on to someone else's hedge.",
            "success": "Nothing further arrives. Bliss.",
            "mild_success": "A reminder comes, and you use it as a coaster.",
            "mild_failure": "You keep thinking about the goat.",
            "failure": "A second survey asks why you didn't answer the first.",
            "critical_failure": "The goat delivers the third one in person, at five in the morning.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
