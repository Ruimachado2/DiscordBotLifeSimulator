# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_one_percent [gadgets/one_percent.py]: beg_for_a_charger on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows tech_one_percent, when "beg_for_a_charger" went badly.

EVENT = {
    "id": "after_tech_one_percent_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "tech_one_percent",
        "option": "beg_for_a_charger",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Cable Collection",
    "description": "Begging strangers for a charger went so badly that you swore never again. Now you've bought, found and hoarded so many cables that **a great knot of them** fills a whole drawer and part of the floor.",
    "options": [
        {
            "label": "Untangle the lot",
            "description": "One evening, one very long knot.",
            "critical_success": "You free every cable and find an old gadget at the bottom that sells for a tidy sum.",
            "success": "Neat coils and a sense of triumph.",
            "mild_success": "You free four and give up on the rest.",
            "mild_failure": "You've only made it tighter.",
            "failure": "You trip and take the lamp with you.",
            "critical_failure": "The knot gets your ankle and you break something expensive escaping.",
            "effects": {"intelligence": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Become the charger person",
            "description": "Carry them all and help the stranded.",
            "critical_success": "You rescue a stranger on one per cent who turns out to be very generous indeed.",
            "success": "People are so grateful. You're a local hero.",
            "mild_success": "You help one person, with the third cable you try.",
            "mild_failure": "Nobody's phone has the same kind of plug.",
            "failure": "Someone walks off with your best one.",
            "critical_failure": "Your bag of cables is mistaken for eels and causes a scene.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Bin them all",
            "description": "Start again with one good one.",
            "critical_success": "A scrap man pays you by the pound, and you feel light as air.",
            "success": "A clear floor and a clear head.",
            "mild_success": "You keep a few, just in case.",
            "mild_failure": "You binned the only one that worked.",
            "failure": "You have to buy a new one at station prices.",
            "critical_failure": "The bin lorry driver finds a live one, and you're billed for the sparks.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": 20},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
    ],
}
