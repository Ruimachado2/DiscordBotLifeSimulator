# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_road_march [geese/road_march.py]: wait_with_your_head_bowed on a win (in 2 to 6 days)
# May book:
#   road_patrol [geese/road_patrol.py]: carry on a win (in 4 to 10 days)
# --- End of story links ---

# The sign-holder noticed you waiting.

EVENT = {
    "id": "road_sign",
    "followup_only": True,
    "once": True,
    "after": {
        "event": "geese_road_march",
        "option": "wait_with_your_head_bowed",
        "in_days": [2, 6],
        "outcome": "win",
    },
    "title": "The Crossing Goose",
    "description": "The goose with the stop sign has found you. It has a cold. It holds out **the sign**, looks at the main road, and looks at you.",
    "options": [
        {
            "label": "Take the sign",
            "description": "An honour, apparently.",
            "critical_success": "Not one goose is delayed. You're paid in old coins and the column salutes on the way past.",
            "success": "A clean crossing. You get a nod to keep.",
            "mild_success": "They cross, grumbling.",
            "mild_failure": "A lorry doesn't stop for you.",
            "failure": "You drop the sign.",
            "critical_failure": "You stop the geese and wave the cars on.",
            "key": "carry",
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+XS"},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Offer a cough sweet instead",
            "key": "offer_a_lozenge_instead",
            "description": "Get well soon.",
            "critical_success": "The goose is so touched that it brings you a wallet it found, nothing missing.",
            "success": "It takes the cough sweet and bows.",
            "mild_success": "It takes it.",
            "mild_failure": "It was lemon. Wrong.",
            "failure": "It thinks you're after the sign.",
            "critical_failure": "It thinks you're poisoning it.",
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Say you're not qualified",
            "description": "Back away.",
            "critical_success": "It respects the honesty so much it gives you a feather that gets you a free bus home for ever, and a refund.",
            "success": "It accepts this.",
            "mild_success": "It sneezes and lets you go.",
            "mild_failure": "It follows you.",
            "failure": "It puts the sign in your hands anyway, and leaves.",
            "critical_failure": "It reports you.",
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
