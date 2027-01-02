# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   diy_flatpack_bookcase [diy/flatpack_bookcase.py]: load on a win (in 2 days)
# --- End of story links ---

# It Was Load-Bearing

EVENT = {
    "id": "diy_spare_part_wakes",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "It Was an Important Part",
    "after": {"event": "diy_flatpack_bookcase", "option": "load", "outcome": "win", "in_days": 2},
    "conditions": {"flags": ["diy_spare_part"]},
    "description": "At three in the morning, the bookcase with the missing part creaks. Then it creaks again, and it's clearly saying something.",
    "options": [
        {
            "label": "Fit the part now",
            "description": "In your pyjamas.",
            "critical_success": "It clicks home. The bookcase sighs with relief and in the morning there's money on the top shelf.",
            "success": "The part goes in and the muttering stops.",
            "mild_success": "It goes in sideways. The bookcase grumbles but sleeps.",
            "mild_failure": "You drop the part behind it and can't reach.",
            "failure": "The bookcase drops a shelf onto your foot.",
            "deadly": "Lain on by a bookcase that had had enough",
            "critical_failure": "The bookcase lies down on top of you, shelf by shelf, and will not talk about it. It will not get up either, and that's the end.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "sets": {"flags": ["-diy_spare_part"]},
        },
        {
            "label": "Talk to it nicely",
            "key": "talk_it_round",
            "description": "Everyone just wants to be heard.",
            "critical_success": "You talk till dawn about pine forests. It now recommends excellent books.",
            "success": "It settles down once you promise not to overload it.",
            "mild_success": "It agrees to creak only on weekends.",
            "mild_failure": "It talks about its other parts for hours.",
            "failure": "It takes offence and drops every book one at a time.",
            "critical_failure": "It tells the wardrobe. Now the wardrobe isn't speaking to you either.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "intelligence": "+S"},
            "sets": {"rep": {"appliances": "+1"}},
            "failure_sets": {"rep": {"appliances": "-1"}},
        },
        {
            "label": "Put a cushion over your head",
            "description": "Furniture can wait.",
            "critical_success": "You sleep like a stone. By morning the bookcase has fixed itself and seems embarrassed.",
            "success": "You drift off. It gives up.",
            "mild_success": "You doze between creaks.",
            "mild_failure": "You lie awake thinking of what to say back.",
            "failure": "It gets louder until you give in at five.",
            "critical_failure": "You wake to find it standing over the bed.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 20},
        },
    ],
}
