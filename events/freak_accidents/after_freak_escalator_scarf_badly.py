# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_escalator_scarf [freak_accidents/escalator_scarf.py]: shout_for_help on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows freak_escalator_scarf, when "shout_for_help" went badly.

EVENT = {
    "id": "after_freak_escalator_scarf_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_escalator_scarf",
        "option": "shout_for_help",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Lost Property",
    "description": "Your shouts on the escalator didn't bring the help you hoped for. Today a brown paper parcel arrives from the shopping centre's lost property: **what is left of your scarf**, with a card saying 'Sorry, we found most of it'.",
    "options": [
        {
            "label": "Knit it back together",
            "description": "Needles, patience and new wool.",
            "critical_success": "It comes out longer, softer and better than before, and a stranger offers to buy the pattern.",
            "success": "Good as new, with a jaunty stripe.",
            "mild_success": "Wearable, if lumpy.",
            "mild_failure": "You knit it to your own sleeve.",
            "failure": "You drop every stitch and the wool cost a bit.",
            "critical_failure": "You end up with one enormous mitten and a needle in your thigh.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Write an angry letter",
            "key": "write_a_strong_letter",
            "description": "Somebody should pay for this.",
            "critical_success": "The centre replies with an apology, vouchers and a generous cheque.",
            "success": "They send a modest sum for a new scarf.",
            "mild_success": "They send a voucher for a pretzel.",
            "mild_failure": "They reply to say the button was clearly labelled.",
            "failure": "They send a form, then another form.",
            "critical_failure": "They send an invoice for cleaning wool out of the machinery.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Wear it as it is",
            "description": "Short, chewed and proud.",
            "critical_success": "It starts a fashion. By the weekend half of town is snipping their scarves.",
            "success": "People say it has character. So do you.",
            "mild_success": "It keeps about a third of your neck warm.",
            "mild_failure": "You catch a sniffle.",
            "failure": "Someone asks if a dog did it.",
            "critical_failure": "It catches on a bus door and you're walked to the next stop.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
