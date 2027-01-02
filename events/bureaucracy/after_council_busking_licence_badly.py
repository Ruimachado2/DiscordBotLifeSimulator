# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_busking_licence [bureaucracy/council_busking_licence.py]: argue_for_the_freedom_of_humming on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows council_busking_licence, when "argue_for_the_freedom_of_humming" went badly.

EVENT = {
    "id": "after_council_busking_licence_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_busking_licence",
        "option": "argue_for_the_freedom_of_humming",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Secret Hummers",
    "description": "Your stand for the freedom of humming by the war memorial ended badly. A note has found you: **'We hum too. Launderette, Wednesday. Come quietly.'**",
    "options": [
        {
            "label": "Join them",
            "description": "Behind the big dryers",
            "critical_success": "Twenty voices, one spin cycle, pure joy. You walk home feeling very proud.",
            "success": "A lovely hum among friends.",
            "mild_success": "It's nice, though one man only knows adverts.",
            "mild_failure": "You're put on low notes, which you haven't got.",
            "failure": "You hum too loudly and are asked to think about what you've done.",
            "critical_failure": "A council officer is in the service wash. Everyone gets a fine, and they look at you.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Get a proper licence",
            "description": "Do it by the book",
            "critical_success": "You pass with distinction and a busker's hat full of coins follows.",
            "success": "Licensed. You hum in broad daylight and people pay a little.",
            "mild_success": "You're licensed to hum, but only in one key.",
            "mild_failure": "The exam asks you to hum a silence.",
            "failure": "You fail on feeling: too much of it.",
            "critical_failure": "You fill in the singing form by mistake and are billed for an opera.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-M"},
            "standing": {"critical_success": {"council": "+1"}},
        },
        {
            "label": "Give up humming",
            "description": "Whistle instead. No, not that",
            "critical_success": "You find the inner hum. Nobody can ever ban it, and it's wonderful.",
            "success": "You feel calm and law-abiding.",
            "mild_success": "You manage until the adverts come on.",
            "mild_failure": "You hum in your sleep and wake yourself up.",
            "failure": "Holding it in gives you a funny head.",
            "critical_failure": "It all bursts out at once in a very quiet library.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
    ],
}
