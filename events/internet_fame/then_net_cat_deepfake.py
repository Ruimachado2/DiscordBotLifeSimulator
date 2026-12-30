# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_net_cat_deepfake [internet_fame/after_net_cat_deepfake.py]: sign_as_the_cat on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_net_cat_deepfake, when "sign_as_the_cat" went well.

EVENT = {
    "id": "then_net_cat_deepfake",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_net_cat_deepfake",
        "option": "sign_as_the_cat",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Face of the Tin",
    "description": "You signed the pet food deal as the cat with your face, and it paid off in some shape. Now the company wants **the cat in person** at the grand opening of a new pet shop.",
    "options": [
        {
            "label": "Turn up with whiskers on",
            "description": "Give them a cat",
            "critical_success": "You are the most convincing cat they have ever met, and the fee has an extra nought.",
            "success": "They pay up, and a small child is thrilled.",
            "mild_success": "You get paid, though your whiskers slide off.",
            "mild_failure": "You are asked to purr into a microphone and can't.",
            "failure": "A real dog takes against you.",
            "critical_failure": "Your whiskers fall into the buffet, and you're billed for the sausage rolls.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Confess at the ribbon",
            "description": "Tell them all it's you",
            "critical_success": "The crowd adores you for it, the company laughs and hires you on the spot as yourself.",
            "success": "Gasps, then applause. It feels marvellous to be you.",
            "mild_success": "They take it well, apart from the man holding the cat treats.",
            "mild_failure": "Nobody hears you over the parrot.",
            "failure": "The company looks at its contract very hard.",
            "critical_failure": "They want the whole fee back, loudly, beside the hamsters.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Send a cardboard cutout",
            "description": "Be there in spirit",
            "critical_success": "The cutout is so popular that people queue for photographs, and the company sends a bonus.",
            "success": "It stands there all day and nobody complains.",
            "mild_success": "It does the job until a breeze gets up.",
            "mild_failure": "It falls on the ribbon before the cutting.",
            "failure": "A puppy eats the left ear.",
            "critical_failure": "The cutout goes through the shop window.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
