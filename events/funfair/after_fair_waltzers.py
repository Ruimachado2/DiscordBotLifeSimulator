# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fair_waltzers [funfair/waltzers.py]: hold_everyone_s_coats on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows fair_waltzers, when "hold_everyone_s_coats" went badly.

EVENT = {
    "id": "after_fair_waltzers",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fair_waltzers",
        "option": "hold_everyone_s_coats",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Unclaimed Coat",
    "description": "Your stint **holding coats by the waltzers** went wrong. When you got home there was one coat left over your arm that belongs to nobody you know. In the pocket is a raffle ticket with a winning number.",
    "options": [
        {
            "label": "Hand it all in",
            "description": "Coat, ticket and all.",
            "critical_success": "The owner is so delighted that they share the prize with you, a splendid hamper and some cash.",
            "success": "The owner's found, and sends a grateful box of fudge.",
            "mild_success": "The fair takes it in, with a vague sort of thanks.",
            "mild_failure": "You queue at lost property for an age.",
            "failure": "The owner says there was money in that pocket.",
            "critical_failure": "The owner accuses you of theft in front of the whole fair.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-XS"},
            "critical_failure_effects": {"social": -30, "stress": 25},
        },
        {
            "label": "Claim the prize",
            "description": "Finders, keepers?",
            "critical_success": "It's a large cash prize and nobody ever asks a thing.",
            "success": "You collect a decent prize and try not to think.",
            "mild_success": "You collect a novelty mug.",
            "mild_failure": "The ticket is from last year.",
            "failure": "The owner is standing at the prize table.",
            "critical_failure": "The prize is a goat, and the owner wants paying for the coat.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Wear it about town",
            "description": "Someone will recognise it.",
            "critical_success": "The owner spots it, laughs, and takes you for chips. You're friends for life.",
            "success": "The owner finds you by teatime.",
            "mild_success": "A stranger claims it, plausibly.",
            "mild_failure": "It smells of onions and nobody comes near.",
            "failure": "A goose takes an interest in the lining.",
            "critical_failure": "You're chased down the high street by the wrong owner.",
            "effects": {"social": "+M"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
            "checks": {"social": 1},
        },
    ],
}
