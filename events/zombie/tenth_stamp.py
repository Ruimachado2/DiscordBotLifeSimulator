# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   zombie_smoothie [zombie/immortality_smoothie.py]: order_a_normal_coffee on a big win (in 8 to 20 days)
# --- End of story links ---

# Ten coffees at the zombie juice bar.

EVENT = {
    "id": "zombie_tenth_stamp",
    "conditions": {"form": "human"},
    "once": True,
    "followup_only": True,
    "after": {
        "event": "zombie_smoothie",
        "option": "order_a_normal_coffee",
        "outcome": "big_win",
        "in_days": [8, 20],
    },
    "title": "The Tenth Stamp",
    "description": "You've been going to LIVE FOREVER for flat whites every week, and today the very grey man stamps your card for the tenth time.\n\n'Free drink,' he groans, delighted, and slides an immortality smoothie across the counter. It is already moving.",
    "options": [
        {
            "label": "Swap it for another flat white",
            "description": "Loyalty works both ways.",
            "critical_success": "He's so touched that you stuck to coffee that he gives you the recipe for the best flat white in town.",
            "success": "He shrugs, slowly, and makes you a lovely coffee.",
            "mild_success": "He makes the coffee, but you lose the card.",
            "mild_failure": "He is hurt, and the foam says so.",
            "failure": "He puts a splash of the smoothie in anyway. You spot it just in time, mostly.",
            "critical_failure": "He bars you from the only good coffee in town.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-M"},
        },
        {
            "label": "Pour it into the plant",
            "description": "The pot by the door looks sturdy.",
            "critical_success": "The plant perks up and hands you a tip of its own. You leave a richer person.",
            "success": "The plant drinks it quietly. Nobody is any the wiser.",
            "mild_success": "The plant groans. You leave before it says anything else.",
            "mild_failure": "The plant throws it back, mostly over your shoes.",
            "failure": "He sees you, and the silence lasts a very long time.",
            "critical_failure": "The plant follows you home, very slowly, over several days.",
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Take it home to think about it",
            "description": "No need to decide today.",
            "critical_success": "You leave it on the side and it crawls back to the shop on its own, leaving a voucher.",
            "success": "It sits at the back of the fridge, being somebody else's problem.",
            "mild_success": "It sits in the fridge and turns the milk, then the cheese.",
            "mild_failure": "It gets out in the night. Cleaning it up takes all morning.",
            "failure": "It climbs into bed with you. You will not sleep well for a while.",
            "critical_failure": "You drink it by mistake in the dark and spend a very grey, very unwell week.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": "-M", "stress": "+XS"},
        },
    ],
}
