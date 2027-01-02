# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_sunburn_stripe [travel_mishaps/sunburn_stripe.py]: embrace_the_look on a win (in 2 to 8 days)
# --- End of story links ---

# Follows travel_sunburn_stripe, when "embrace_the_look" went well.

EVENT = {
    "id": "after_travel_sunburn_stripe_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "travel_sunburn_stripe",
        "option": "embrace_the_look",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Face of Sun Safety",
    "description": "The group photo with your two white eye circles, which you took in such good spirit, has found its way to the pharmacy. They'd like to use your face on **a sun cream poster**.\n\nThe working slogan is DON'T BE LIKE THIS ONE.",
    "options": [
        {
            "label": "Say yes, proudly",
            "description": "It's for a good cause.",
            "critical_success": "The poster is a sensation. You're paid well and people ask you to sign bottles.",
            "success": "A modest fee and a little local fame.",
            "mild_success": "It's printed very small, by the corn plasters.",
            "mild_failure": "Your face has been stretched to fit a bus shelter.",
            "failure": "Children point and laugh.",
            "critical_failure": "They add flies, peeling skin and your full name.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Negotiate the slogan",
            "description": "Something kinder, please.",
            "critical_success": "They change it to YOU LOOK GREAT IN FACTOR 50, pay double and throw in a year's supply.",
            "success": "They settle on something gentle.",
            "mild_success": "They drop one word, leaving BE LIKE THIS ONE.",
            "mild_failure": "They go with a worse one.",
            "failure": "They drop you for a boiled ham.",
            "critical_failure": "They use both slogans, on every bus in the county, without paying.",
            "effects": {"intelligence": "+S", "money": "+XS"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+L", "success": "+S"},
        },
        {
            "label": "Turn it down",
            "description": "And wear a hat from now on.",
            "critical_success": "You find a splendid hat that suits you so well that people stop you in the street to admire it.",
            "success": "Sensible. Your skin thanks you.",
            "mild_success": "The hat is large and slightly silly.",
            "mild_failure": "They use the photo anyway, with a black bar that hides nothing.",
            "failure": "Your new hat blows into the sea on its first outing.",
            "critical_failure": "You go out without the cream to prove a point, and come home striped all over.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"health": -15, "happiness": "-S"},
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-S",
            },
        },
    ],
}
