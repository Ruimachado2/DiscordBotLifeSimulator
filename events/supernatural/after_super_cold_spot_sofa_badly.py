# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_cold_spot_sofa [supernatural/cold_spot_sofa.py]: offer_it_a_cushion on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows super_cold_spot_sofa, when "offer_it_a_cushion" went badly.

EVENT = {
    "id": "after_super_cold_spot_sofa_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "super_cold_spot_sofa",
        "option": "offer_it_a_cushion",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Now There Are Two",
    "description": "Your cushion went down very badly with the cold spot, and it seems to have **sent for moral support**. There's now a second, smaller cold patch on the right side of the sofa.\n\nThe middle seat is all that's left, and it's draughty from both sides.",
    "options": [
        {
            "label": "Sit between them",
            "description": "It's your sofa.",
            "critical_success": "You hold your ground so calmly that both patches warm up out of respect. Best sit down in weeks.",
            "success": "They edge apart and give you room.",
            "mild_success": "You manage one programme with your coat on.",
            "mild_failure": "They close in. You lose feeling in both elbows.",
            "failure": "You catch a shocking cold.",
            "critical_failure": "You wake at dawn frozen in the shape of someone sitting very firmly.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"health": 1},
        },
        {
            "label": "Put the kettle on for them",
            "description": "Nobody can stay cross with a cup of tea.",
            "critical_success": "Two cups steam, then empty. The sofa is warm for good, and somebody has plumped the cushions.",
            "success": "The tea goes cold at once, but in a friendly way.",
            "mild_success": "One of them accepts. The other is thinking about it.",
            "mild_failure": "You've used the wrong mugs, judging by the chill.",
            "failure": "The tea freezes and cracks the mug.",
            "critical_failure": "A third patch arrives, having heard there's tea.",
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Use them for food",
            "description": "Free refrigeration.",
            "critical_success": "The butter has never been better, and you sell ice lollies off the arm of the sofa all week.",
            "success": "Your milk keeps beautifully. Visitors are confused.",
            "mild_success": "The yoghurt stays cool. The cold spot doesn't comment.",
            "mild_failure": "The patches move whenever you put something down.",
            "failure": "Your shopping freezes solid to the upholstery.",
            "critical_failure": "The food vanishes overnight and there's a cleaning bill for what's left of the sofa.",
            "effects": {"intelligence": "+S", "money": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
