# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_council_allotment_list [bureaucracy/after_council_allotment_list.py]: make_it_right_with_cake on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_council_allotment_list, when "make_it_right_with_cake" went well.

EVENT = {
    "id": "then_council_allotment_list",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_council_allotment_list",
        "option": "make_it_right_with_cake",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "He's Got His Plot",
    "description": "You **made things right with cake** for the man at number one. He's back with his folding chair and amazing news: after all that waiting he has got an allotment, and he wants you to dig the first hole.",
    "options": [
        {
            "label": "Dig it for him",
            "description": "A proper, square, ceremonial hole.",
            "critical_success": "The spade strikes an old tin of coins. He splits it with you and says the wait was worth it.",
            "success": "A lovely hole. He plants one bean and sits down to watch it, entirely happy.",
            "mild_success": "A decent hole, slightly round.",
            "mild_failure": "You hit a pipe.",
            "failure": "The spade snaps and he says he's waited too long for this.",
            "critical_failure": "You step back to admire it and fall in.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Teach him to plant",
            "description": "He has only ever practised waiting.",
            "critical_success": "He takes to it at once. All summer you find vegetables on your step.",
            "success": "He gets the idea and shakes your hand warmly.",
            "mild_success": "He plants things upside down, but with love.",
            "mild_failure": "He waits for you to do everything.",
            "failure": "He tells you he liked waiting on the list better.",
            "critical_failure": "He pulls up the seeds hourly to check and blames your method.",
            "effects": {"social": "+S", "health": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
        },
        {
            "label": "Bring more cake",
            "description": "It worked last time.",
            "critical_success": "A big party cake for the new plot. He's almost in tears, and so is everyone on the allotments.",
            "success": "Cake on an upturned bucket. A perfect afternoon.",
            "mild_success": "Good cake, muddy plates.",
            "mild_failure": "The wasps find it first.",
            "failure": "He says you can't solve everything with cake.",
            "critical_failure": "You trip and the cake is planted.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-XS"},
        },
    ],
}
