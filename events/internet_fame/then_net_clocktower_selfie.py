# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_net_clocktower_selfie [internet_fame/after_net_clocktower_selfie.py]: offer_a_peace_offering on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_net_clocktower_selfie, when "offer_a_peace_offering" went badly.

EVENT = {
    "id": "then_net_clocktower_selfie",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_net_clocktower_selfie",
        "option": "offer_a_peace_offering",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "No Peas, No Peace",
    "description": "Your peace offering did not satisfy the duck. It has been outside ever since, and this morning **it followed you to the bus stop**.",
    "options": [
        {
            "label": "Bring it sweetcorn",
            "description": "Upgrade the offering",
            "critical_success": "It takes one kernel, looks you in the eye and becomes your devoted friend. People stop to admire you both.",
            "success": "The duck is content and waddles home.",
            "mild_success": "It accepts, and will expect the same tomorrow.",
            "mild_failure": "It takes the tin and leaves the corn.",
            "failure": "It tells the other ducks, who have strong opinions.",
            "critical_failure": "Ducks surround you at the bus stop and you drop your bus money down a drain.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": 20},
            "conduct": "kind",
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-XS",
                "critical_failure": "-S",
            },
        },
        {
            "label": "Outpace it",
            "description": "A brisk detour",
            "critical_success": "You are so swift and nimble that you arrive early, pink-cheeked and feeling splendid.",
            "success": "You get away from it at the chemist's.",
            "mild_success": "You get away from it, after running three laps.",
            "mild_failure": "It knows a short cut.",
            "failure": "You run into a postbox.",
            "critical_failure": "You trip in the high street and the duck stands on your back.",
            "effects": {"fitness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Get on the bus with it",
            "description": "Share the journey",
            "critical_success": "The whole bus loves it, the driver lets you ride for free and the photo is the best you've ever taken.",
            "success": "It sits beside you like a gentleman.",
            "mild_success": "A mostly calm ride, with one hiss.",
            "mild_failure": "The driver does not allow ducks.",
            "failure": "It gets your window seat.",
            "critical_failure": "It goes wild upstairs and the bus has to stop.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
    ],
}
