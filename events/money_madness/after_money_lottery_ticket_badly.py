# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_lottery_ticket [money_madness/lottery_ticket.py]: hand_the_found_ticket_to_the_stranger on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows money_lottery_ticket, when "hand_the_found_ticket_to_the_stranger" went badly.

EVENT = {
    "id": "after_money_lottery_ticket_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "money_lottery_ticket",
        "option": "hand_the_found_ticket_to_the_stranger",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Pigeon Sends Word",
    "description": "You gave a **found ticket to a stranger**. It was a kind idea, but it went very badly. Today the shopkeeper says a pigeon has been waiting outside for you, and it looks like it has something to tell you.",
    "options": [
        {
            "label": "Follow the pigeon",
            "description": "It may know things",
            "critical_success": "It leads you to a lost purse with a grateful owner and a splendid reward.",
            "success": "You find a tenner under a bench. The pigeon takes a bow.",
            "mild_success": "It leads you to half a pasty. It is trying its best.",
            "mild_failure": "It walks you round the block three times.",
            "failure": "It leads you into a muddy ditch.",
            "critical_failure": "It leads you to the top of a fire escape and leaves.",
            "effects": {"happiness": "+M", "fitness": "+XS"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Buy your own ticket",
            "description": "Your luck, your way",
            "critical_success": "Your numbers come up. Not the jackpot, but enough to make you dance on the pavement.",
            "success": "A tidy little win. The curse, if there was one, is broken.",
            "mild_success": "You win a free go, which wins nothing.",
            "mild_failure": "Not one number.",
            "failure": "You're off by one on every number, which feels personal.",
            "critical_failure": "You buy ten in a frenzy and drop the lot down a drain.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "money_gained": {"critical_success": "+L", "success": "+S"},
            "money_lost": {
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Swear off luck",
            "description": "A sensible hobby instead",
            "critical_success": "You start making jam, you are brilliant at it and you sell it all.",
            "success": "You spend the money you'd have gambled on seeds. Very soothing.",
            "mild_success": "You last a week before guessing the weight of a cake.",
            "mild_failure": "You keep hearing numbers.",
            "failure": "Your new hobby is more expensive than any ticket.",
            "critical_failure": "You win the raffle you didn't enter: a mountain of bath salts that brings you out in a rash.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S"},
        },
    ],
}
