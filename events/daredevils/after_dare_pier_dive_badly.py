# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_pier_dive [daredevils/pier_dive.py]: read_the_sign_out_loud on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows dare_pier_dive, when "read_the_sign_out_loud" went badly.

EVENT = {
    "id": "after_dare_pier_dive_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_pier_dive",
        "option": "read_the_sign_out_loud",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Harbour's New Sign",
    "description": "You read that 'NO DIVING' sign aloud and ended up off the pier anyway. The harbourmaster has heard, and wants your **expert opinion** on a new sign.",
    "options": [
        {
            "label": "Suggest something clear",
            "description": "Big letters, no nonsense",
            "critical_success": "Your wording stops every diver for good. There's a little plaque and an envelope for you.",
            "success": "A good plain sign goes up. Nobody argues.",
            "mild_success": "It's clear, but someone's already written on it.",
            "mild_failure": "There's no room for all your words.",
            "failure": "Your spelling goes up in two-foot letters.",
            "critical_failure": "The sign reads 'DIVING'. A queue forms, and you're blamed.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "standing": {
                "critical_success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Demonstrate the danger",
            "description": "In armbands, sensibly",
            "critical_success": "Your careful talk on tides has the lads taking notes. You're made honorary water warden.",
            "success": "A sensible demonstration. Everyone stays dry.",
            "mild_success": "They listen until the chip van arrives.",
            "mild_failure": "A gull shouts at you the whole time.",
            "failure": "You slip off the step mid-warning.",
            "critical_failure": "You go in again, in front of the harbourmaster and a school outing.",
            "effects": {"fitness": "+S", "social": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "conduct": "kind",
        },
        {
            "label": "Decline and buy chips",
            "description": "Your pier days are over",
            "critical_success": "The chips are perfect and the man in the van gives you extra for your troubles.",
            "success": "Hot chips, dry clothes. Bliss.",
            "mild_success": "Good chips. The harbourmaster looks disappointed.",
            "mild_failure": "A gull takes the biggest one.",
            "failure": "Someone recognises you and does an impression.",
            "critical_failure": "The whole pier calls you 'Splash' from now until teatime, loudly.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
            },
        },
    ],
}
