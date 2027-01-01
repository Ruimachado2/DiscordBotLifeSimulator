# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_haunted_biscuit_tin [supernatural/haunted_biscuit_tin.py]: do_what_the_tin_says on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows super_haunted_biscuit_tin, when "do_what_the_tin_says" went badly.

EVENT = {
    "id": "after_super_haunted_biscuit_tin_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "super_haunted_biscuit_tin",
        "option": "do_what_the_tin_says",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Tin Makes Amends",
    "description": "Since its last tip led you nowhere much, the old biscuit tin has been **desperate to make it up to you**. It hasn't stopped offering advice since breakfast.\n\n'Socks,' it whispers. 'Under the stairs. Tuesday. No, wait.'",
    "options": [
        {
            "label": "Give it another go",
            "description": "Everyone deserves a second chance.",
            "critical_success": "Under the stairs you find a fat envelope of forgotten money, and the tin hums with pride.",
            "success": "It's right this time: your missing gloves. You're both relieved.",
            "mild_success": "You find one of the gloves.",
            "mild_failure": "You find the stairs.",
            "failure": "You bang your head and find nothing.",
            "critical_failure": "You pull out the wrong box and the whole cupboard empties itself over you.",
            "critical_success_effects": {"money": 250},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Ask it to take a rest",
            "description": "Kindly, with the lid on.",
            "critical_success": "The tin sighs happily and sleeps. When it wakes it gives one perfect tip, and saves you a fortune.",
            "success": "It settles down. The house is peaceful.",
            "mild_success": "It whispers more quietly.",
            "mild_failure": "It sulks, loudly.",
            "failure": "It talks through the lid all night.",
            "critical_failure": "It bursts open and fires cotton reels at you.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Put biscuits in it",
            "description": "Let it be what it says on the lid.",
            "critical_success": "The tin is so fulfilled that the biscuits are still there, fresh and plentiful, however many you eat.",
            "success": "A full tin, a contented whisper and a nice sit down.",
            "mild_success": "It accepts custard creams only.",
            "mild_failure": "It eats them.",
            "failure": "You've used the wrong sort, and it tells you all evening.",
            "critical_failure": "Crumbs in the sewing things. Pins in the biscuits. You learn the hard way.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
    ],
}
