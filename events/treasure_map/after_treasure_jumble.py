# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   treasure_jumble [treasure_map/jumble.py]: help_with_the_teas on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows treasure_jumble, when "help_with_the_teas" went badly.

EVENT = {
    "id": "after_treasure_jumble",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "treasure_jumble",
        "option": "help_with_the_teas",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Your Turn at the Tea Urn",
    "description": "After **the trouble with the teas at the auction**, you'd hoped that was that. But your name has appeared on the list of people who look after the church hall tea urn, every Friday until further notice.",
    "options": [
        {
            "label": "Face the urn again",
            "description": "Show it who's boss.",
            "critical_success": "You and the urn reach an understanding. The tips saucer overflows and they insist you keep it.",
            "success": "A faultless morning. Even the urn purrs.",
            "mild_success": "The tea's lukewarm, but nobody's scalded.",
            "mild_failure": "The urn holds back until you've turned away.",
            "failure": "It goes off like a whistle in the middle of the minute's silence.",
            "critical_failure": "It boils dry, fuses the hall lights and looks pleased. You pay for the bulbs.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
            "standing": {"success": {"neighbours": "+1"}, "critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Bring a big flask",
            "description": "Don't use the urn at all.",
            "critical_success": "Your flask tea is so good that they stop using the urn and pay you for your recipe.",
            "success": "Everyone gets a decent cup. The urn sulks.",
            "mild_success": "It runs out after eight cups.",
            "mild_failure": "Somebody says it's not the same.",
            "failure": "You've brought soup.",
            "critical_failure": "The flask and the urn start a fight and the pensioners run from the steam.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 15},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Cross your name off",
            "description": "Quietly, with a firm line.",
            "critical_success": "Somebody else volunteers joyfully and thanks you for making room.",
            "success": "You're off the rota, and free.",
            "mild_success": "You're off the urn but on to the biscuits.",
            "mild_failure": "The vicar saw you do it and says nothing, at length.",
            "failure": "Your name grows back, in capitals.",
            "critical_failure": "You're found mid-crossing-out and put on teas, raffle and toilets.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "selfish",
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-2"}},
        },
    ],
}
