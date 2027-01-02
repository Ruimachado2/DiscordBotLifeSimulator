# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_whispering_drain [supernatural/whispering_drain.py]: ask_it_to_be_a_bit_quieter_at_night on a win (in 2 to 8 days)
# --- End of story links ---

# Follows super_whispering_drain, when "ask_it_to_be_a_bit_quieter_at_night" went well.

EVENT = {
    "id": "after_super_whispering_drain_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "super_whispering_drain",
        "option": "ask_it_to_be_a_bit_quieter_at_night",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Poorly Drain",
    "description": "The drain has been very good about keeping its voice down since you asked, so when it gurgles **feebly** in broad daylight, you notice. The water isn't going anywhere.\n\n'Don't fuss,' it says, in a small, blocked-nose voice.",
    "options": [
        {
            "label": "Unblock it yourself",
            "description": "Gloves on.",
            "critical_success": "Out comes a great knot of peelings and a ring someone lost long ago. The drain is so grateful it sings.",
            "success": "A few goes with the plunger and it's chatty again.",
            "mild_success": "It clears, mostly. It sounds nasal for a day.",
            "mild_failure": "You make it worse and it tells you so.",
            "failure": "The pipe comes apart and the floor is soaked.",
            "critical_failure": "Everything comes back up at once, along with every opinion it's been holding in.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Call a plumber",
            "description": "Leave it to someone with a van.",
            "critical_success": "The plumber has seen chatty drains before, fixes it in minutes and won't take a penny.",
            "success": "A fair price, and a drain restored.",
            "mild_success": "It's fixed, though the plumber was given some fashion advice and charged extra.",
            "mild_failure": "The drain goes silent and the plumber finds nothing.",
            "failure": "The plumber and the drain fall out. You pay for both.",
            "critical_failure": "The drain tells the plumber everything it knows about you.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-M",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Keep it company",
            "description": "Sit by the sink and chat.",
            "critical_success": "You talk till late about everything, and by morning it's cured. It says your jumper is perfect.",
            "success": "It cheers up, and you've had a nice time.",
            "mild_success": "It cheers up a bit, but stays blocked until evening.",
            "mild_failure": "It wants to discuss the jumper.",
            "failure": "You catch its cold, somehow.",
            "critical_failure": "It takes this as an invitation and talks every night again, louder than before.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S", "health": -15},
        },
    ],
}
