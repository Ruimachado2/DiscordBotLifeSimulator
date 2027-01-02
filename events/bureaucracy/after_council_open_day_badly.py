# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_open_day [bureaucracy/council_open_day.py]: try_the_tombola on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows council_open_day, when "try_the_tombola" went badly.

EVENT = {
    "id": "after_council_open_day_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_open_day",
        "option": "try_the_tombola",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Consolation Prize",
    "description": "You got a useless prize on the town hall tombola. The organiser has felt bad ever since and offers you **one more go**, this time from a drawer of things nobody collected.",
    "options": [
        {
            "label": "Take a lucky dip",
            "description": "Eyes shut",
            "critical_success": "You pull out a fat envelope of forgotten money. An old local rule says that whoever finds it keeps it. It's a very handsome sum.",
            "success": "A nice tin of biscuits, still in date.",
            "mild_success": "One good glove. A very good one.",
            "mild_failure": "A set of keys to something.",
            "failure": "A stapler that bites.",
            "critical_failure": "Something that ticks. You've thrown it through a window before you learn it's an old egg timer.",
            "critical_success_effects": {"money": 300},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Politely decline",
            "description": "Your luck is what it is",
            "critical_success": "She's so charmed that she lets you have your photograph taken in the good chair, with no queue. It hangs in the hall.",
            "success": "You shake hands and feel wise.",
            "mild_success": "You decline, then wonder all day.",
            "mild_failure": "She insists, and gives you the civic calendar.",
            "failure": "She takes offence on behalf of the whole tombola.",
            "critical_failure": "Refusing a tombola breaks a bylaw, and there's a fine.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Offer to run the next one",
            "description": "Make it better yourself",
            "critical_success": "Your tombola has only good prizes. The town talks of nothing else, and there's a fee for you.",
            "success": "A fair draw, happy crowd.",
            "mild_success": "It goes well until the tickets stick together.",
            "mild_failure": "You win your own joke prize for losing.",
            "failure": "You put the money for giving change somewhere safe and can't find where.",
            "critical_failure": "You draw every ticket at once and have to pay for the missing money.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "standing": {"critical_success": {"council": "+1"}},
        },
    ],
}
