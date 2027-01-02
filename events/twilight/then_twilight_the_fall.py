# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_twilight_the_fall [twilight/after_twilight_the_fall.py]: join_a_balance_class on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_twilight_the_fall, when "join_a_balance_class" went well.

EVENT = {
    "id": "then_twilight_the_fall",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_twilight_the_fall",
        "option": "join_a_balance_class",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "senior",
    ],
    "title": "Take the Class",
    "description": "**The balance class has been doing you good.** This week the instructor has turned up with her foot in a fluffy boot and says there's nobody she'd rather have standing at the front than you.",
    "options": [
        {
            "label": "Lead the class",
            "description": "Arms out, chin up",
            "critical_success": "The class adores you, someone passes a tin round in thanks and you've never stood so tall.",
            "success": "You lead a fine session with no casualties.",
            "mild_success": "You wobble, they copy it, it counts.",
            "mild_failure": "You call left while doing right.",
            "failure": "You lose your place and make everyone do the hokey cokey.",
            "critical_failure": "You demonstrate the one-legged stand and take the piano lid with you.",
            "effects": {"social": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Just call the moves",
            "description": "From a sturdy chair",
            "critical_success": "You talk them through it so well that they laugh and stand on one leg at once, and they ask for you every week.",
            "success": "Clear calls, happy wobblers.",
            "mild_success": "You forget to say stop.",
            "mild_failure": "A lady in the front row corrects you throughout.",
            "failure": "You nod off between moves.",
            "critical_failure": "You shout 'Down!' meaning the music, and they all try to.",
            "effects": {"social": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Take her some shopping",
            "description": "She can't manage either",
            "critical_success": "She's so grateful that she gives you private lessons and you move like a dancer.",
            "success": "A nice cup of tea and a few tips.",
            "mild_success": "She talks about her toe at length.",
            "mild_failure": "You buy the wrong milk.",
            "failure": "You trip on the boot.",
            "critical_failure": "You carry her up her own stairs, halfway.",
            "effects": {"social": "+S"},
            "failure_effects": {"money": "-S", "stress": "+S"},
            "conduct": "kind",
        },
    ],
}
