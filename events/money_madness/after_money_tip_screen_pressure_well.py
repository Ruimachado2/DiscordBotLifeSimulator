# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_tip_screen_pressure [money_madness/tip_screen_pressure.py]: make_the_barista_a_speech_about_service on a win (in 2 to 8 days)
# --- End of story links ---

# Follows money_tip_screen_pressure, when "make_the_barista_a_speech_about_service" went well.

EVENT = {
    "id": "after_money_tip_screen_pressure_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "money_tip_screen_pressure",
        "option": "make_the_barista_a_speech_about_service",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Invited to Speak",
    "description": "People liked your **speech at the coffee counter** much more than anyone expected. A local group of people who are fed up with card machines has asked you to say a few words at their next meeting.",
    "options": [
        {
            "label": "Give the big speech",
            "description": "Stand on a chair",
            "critical_success": "They all stand up and cheer. They collect money for you, and nobody had to be asked for a tip.",
            "success": "Loud applause and a free supper for your trouble.",
            "mild_success": "Polite clapping. One member wanted to talk about parking.",
            "mild_failure": "You forget what you were saying and end up defending the machine.",
            "failure": "The chair wobbles and you forget your point.",
            "critical_failure": "A card machine at the refreshment table asks for your tip, and you pay thirty per cent in front of everyone.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Propose a tip jar",
            "description": "A gentler way",
            "critical_success": "Cafes all over town bring back jars, and a grateful barista fills your loyalty card for life.",
            "success": "Your sensible idea goes down well and you feel useful.",
            "mild_success": "They'll consider it at a future meeting about meetings.",
            "mild_failure": "Half the room hates jars.",
            "failure": "You're accused of working for the jar industry.",
            "critical_failure": "You pass a jar round to show how it works and someone runs off with it, so you repay everyone.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Turn them down",
            "description": "One speech was enough",
            "critical_success": "You send a note so clever that they read it aloud and post you a voucher.",
            "success": "You drink your coffee at home in lovely, peaceful quiet.",
            "mild_success": "They turn up in the cafe to hear it informally.",
            "mild_failure": "They say you have joined the side of the big coffee companies.",
            "failure": "The barista hears you've abandoned the cause.",
            "critical_failure": "They protest at your door, asking for twenty, twenty-five or thirty per cent of your time.",
            "effects": {"stress": "-M", "health": "+XS"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}
