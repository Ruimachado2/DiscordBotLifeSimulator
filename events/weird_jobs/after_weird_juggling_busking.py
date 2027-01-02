# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   weird_juggling_busking [weird_jobs/juggling_busking.py]: do_the_classic_three_eggs on a win (in 2 to 8 days)
# --- End of story links ---

# Follows weird_juggling_busking, when "do_the_classic_three_eggs" went well.

EVENT = {
    "id": "after_weird_juggling_busking",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "weird_juggling_busking",
        "option": "do_the_classic_three_eggs",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"experiences": ["juggling"]},
    "title": "The Egg Man's Offer",
    "description": "Somebody saw **your egg juggling outside the post office** and liked it. The man from the egg farm wants you to open his new barn, and he's thinking bigger than three.",
    "options": [
        {
            "label": "Juggle six",
            "description": "Twice the eggs, twice the glory.",
            "critical_success": "Six, then seven. He pays you in cash and a lifetime of breakfasts.",
            "success": "Six eggs in the air and a very good fee.",
            "mild_success": "You manage five and call it six.",
            "mild_failure": "One egg lands in the mayor's pocket.",
            "failure": "Broken eggs everywhere.",
            "critical_failure": "All six land on the farmer, who bills you for the eggs and the waistcoat.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Juggle one hen",
            "description": "She seems willing.",
            "critical_success": "She does a somersault, lays in mid-air and you catch it. The crowd loses its mind.",
            "success": "The hen enjoys it enormously. So does the crowd.",
            "mild_success": "She agrees to one gentle toss.",
            "mild_failure": "She'd rather not, and says so.",
            "failure": "She goes for your nose.",
            "critical_failure": "The hens revolt as one and chase you across three fields.",
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+M", "health": -15},
            "checks": {"social": 1},
            "conduct": "selfish",
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Just cut the ribbon",
            "description": "Unicycle only, no eggs.",
            "critical_success": "You cut it while spinning and they pay you extra for being so graceful.",
            "success": "A neat ride, a neat snip.",
            "mild_success": "You wobble, but the ribbon gives way first.",
            "mild_failure": "You ride into the bunting.",
            "failure": "The scissors snag your trousers.",
            "critical_failure": "You pedal straight through the barn and out of the other side, taking the egg display with you.",
            "effects": {"fitness": "+S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S", "success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
