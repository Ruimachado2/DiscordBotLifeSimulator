# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_sea_fortune_booth [seaside/after_sea_fortune_booth.py]: walk_past_humming_loudly on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_sea_fortune_booth, when "walk_past_humming_loudly" went badly.

EVENT = {
    "id": "then_sea_fortune_booth",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_sea_fortune_booth",
        "option": "walk_past_humming_loudly",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Card on the Mat",
    "description": "**Humming past the clockwork clairvoyant did not get you off cleanly.** This morning there's one of her little printed cards on your mat. It says: 'You were flat.'",
    "options": [
        {
            "label": "Go and hum it properly",
            "description": "Head held high",
            "critical_success": "You deliver the whole tune in front of her booth. A crowd applauds and drops coins in your hat.",
            "success": "She nods along and prints 'Better'.",
            "mild_success": "You hit most of the notes. She prints 'Hm'.",
            "mild_failure": "The wind off the pier takes your top note.",
            "failure": "You forget how it goes halfway and she winds herself down.",
            "critical_failure": "She hums it back, correctly, so loudly that the whole pier turns to look at you.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Post her a card back",
            "description": "Two can print",
            "critical_success": "Your reply is so witty that she prints you a second card with tomorrow's lucky raffle number. It wins.",
            "success": "She sends 'Touché', and that's the end of it.",
            "mild_success": "She sends your card back with marks out of ten: six.",
            "mild_failure": "The card jams her slot and you hear her tutting from the street.",
            "failure": "She replies daily.",
            "critical_failure": "She prints your card out again, enlarged, and it's in the booth window.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Put it in the bin",
            "description": "She's a box with a wig",
            "critical_success": "You feel wonderfully sensible and have a lovely, card-free week with an early night every night.",
            "success": "That's that.",
            "mild_success": "It goes in, though you fish it out once to check.",
            "mild_failure": "The next card says 'Still flat'.",
            "failure": "The bin lid keeps lifting to show it to you.",
            "critical_failure": "Every ticket you're handed for a week says 'flat'.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
