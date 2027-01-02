# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_on_mute [gadgets/on_mute.py]: turn_your_camera_off on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows tech_on_mute, when "turn_your_camera_off" went badly.

EVENT = {
    "id": "after_tech_on_mute",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "tech_on_mute",
        "option": "turn_your_camera_off",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Roof Is Now Your Problem",
    "description": "**Switching your camera off** at the village hall meeting did not work out the way you hoped. A parcel has arrived: a bucket, a roof tile and a note of thanks in advance.",
    "options": [
        {
            "label": "Take on the roof",
            "description": "How big can a roof be?",
            "critical_success": "You raise the money, fix the hole and get your name on a plaque, plus a small reward.",
            "success": "The roof is mended and people wave at you in the street.",
            "mild_success": "It's patched. The bucket stays, just in case.",
            "mild_failure": "You spend a week measuring the wrong roof.",
            "failure": "You go up the ladder and can't come down.",
            "critical_failure": "Your foot goes through, followed by the rest of you, all the way to the hall floor. The people on the call are still muted and can only wave.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"health": -15, "stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "standing": {"critical_success": {"neighbours": "+2"}, "success": {"neighbours": "+1"}},
            "deadly": "Went through the village hall roof",
        },
        {
            "label": "Hold a jumble sale",
            "description": "Let the town's attics pay.",
            "critical_success": "An old pot from the back table sells for a fortune, and you get a share for finding it.",
            "success": "A good turnout and a healthy tin.",
            "mild_success": "Enough for half a tile.",
            "mild_failure": "You buy most of it yourself.",
            "failure": "Nobody brings anything but lids.",
            "critical_failure": "It rains through the roof on to all the stock, and you pay for the damage.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"mild_failure": "-S", "critical_failure": "-M"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Resign, unmuted",
            "description": "Say it loud and clear.",
            "critical_success": "Your speech is so clear and heartfelt that someone else volunteers on the spot.",
            "success": "They accept, and take back the bucket.",
            "mild_success": "They accept, but keep you on the tea list.",
            "mild_failure": "You're on mute again.",
            "failure": "You're told nobody can resign mid-roof.",
            "critical_failure": "You're unmuted only for the part where you describe the chairman.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "conduct": "honest",
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
