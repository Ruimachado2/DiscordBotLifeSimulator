# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pigeon_appeal [sports_and_competitions/pigeon_appeal.py]: own_up on a win (in 4 to 10 days)
# --- End of story links ---

# Honesty got noticed.

EVENT = {
    "id": "pigeon_president",
    "followup_only": True,
    "once": True,
    "after": {"event": "pigeon_appeal", "option": "own_up", "in_days": [4, 10], "outcome": "win"},
    "title": "Cup Day",
    "description": "You're the only person at the Pigeon Racing Board anyone believes. **Cup Day** is here, and they want your ruling: a pigeon has arrived by taxi.",
    "options": [
        {
            "label": "Disqualify it",
            "description": "Rules are rules.",
            "critical_success": "The owner confesses to years of taxis and the prize money is shared, partly with you.",
            "success": "The crowd cheers you for being strict.",
            "mild_success": "The crowd accepts it.",
            "mild_failure": "The crowd boos.",
            "failure": "The taxi driver wants paying, by you.",
            "critical_failure": "The pigeon was Mayor {mayor}'s.",
            "money_gained": {"critical_success": "+L"},
            "money_lost": {"critical_failure": "-M"},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Allow it",
            "description": "That's clever thinking.",
            "critical_success": "Taxi racing becomes a sport. You invented it, and you get some of the money.",
            "success": "A popular ruling.",
            "mild_success": "A mixed ruling.",
            "mild_failure": "Every pigeon now wants a taxi.",
            "failure": "The Board splits in two.",
            "critical_failure": "A pigeon arrives by train, and the arguing never ends.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+L"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Resign on the spot",
            "description": "Leave while you're winning.",
            "critical_success": "They present you with a golden crumb, and it's real gold.",
            "success": "A dignified exit.",
            "mild_success": "A quiet exit.",
            "mild_failure": "Nobody hears you.",
            "failure": "They refuse to let you.",
            "critical_failure": "You resign, and fall into the duck pond.",
            "money_gained": {"critical_success": "+L"},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
