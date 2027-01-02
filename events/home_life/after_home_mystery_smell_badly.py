# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_mystery_smell [home_life/mystery_smell.py]: learn_to_live_with_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows home_mystery_smell, when "learn_to_live_with_it" went badly.

EVENT = {
    "id": "after_home_mystery_smell_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "home_mystery_smell",
        "option": "learn_to_live_with_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Smell With a Reputation",
    "description": "You chose to **live with the mystery smell**, and people heard about it. Whatever happened to that one, there's a smell in the hallway again today, and a neighbour is asking over the fence if they can come and have a sniff.",
    "options": [
        {
            "label": "Host a sniffing party",
            "description": "Many noses, one mystery",
            "critical_success": "A retired tea taster traces it to a forgotten pot behind the boiler. The applause is long and the air is sweet.",
            "success": "Between you, you track it down and throw it out. You all have cake with the windows open.",
            "mild_success": "They narrow it down to 'somewhere upstairs-ish', which is progress.",
            "mild_failure": "Everyone has an idea and nobody can smell where it is. They eat all your biscuits.",
            "failure": "They agree the smell is worse than you thought and tell the whole street.",
            "critical_failure": "One guest pretends to faint. The street now crosses the road at your gate.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Call in a professional",
            "description": "Pay a smell expert",
            "critical_success": "The expert finds it in seconds. She enjoys the case so much that she doesn't charge you, and gives you a scented plant.",
            "success": "A tidy woman with a clipboard finds the cause, removes it and charges fairly.",
            "mild_success": "She finds one of the smells. There turn out to be two.",
            "mild_failure": "She sniffs for an hour, shrugs and sends a bill.",
            "failure": "She says the smell 'has character' and charges extra for saying so.",
            "critical_failure": "She pulls up three floorboards, finds nothing and leaves them up.",
            "effects": {"stress": "-M", "health": "+XS"},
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
            "label": "Name it and move on",
            "description": "If it lives here, be civil",
            "critical_success": "You introduce it to guests with such confidence that they find it charming. You stop noticing it entirely.",
            "success": "Giving it a name takes all the sting out. Life goes on.",
            "mild_success": "It helps a bit, except at breakfast.",
            "mild_failure": "A visitor asks who you're talking to.",
            "failure": "The smell, now encouraged, moves into your coat.",
            "critical_failure": "Your clothes carry it to town, where a shop assistant opens all the doors.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "social": "-XS"},
        },
    ],
}
