# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   bus_hallway_machine [public_transport/hallway_machine.py]: let_it_trade on a win (in 6 to 14 days)
# --- End of story links ---

# Follows letting the hallway ticket machine trade.

EVENT = {
    "id": "bus_machine_accounts",
    "title": "The Machine Does Its Accounts",
    "description": "The ticket machine in your hallway has printed its accounts. The roll runs down the hall, out of the door and most of the way to the gate. It would like you to check them.",
    "after": {
        "event": "bus_hallway_machine",
        "option": "let_it_trade",
        "outcome": "win",
        "in_days": [6, 14],
    },
    "once": True,
    "options": [
        {
            "label": "Check every line",
            "description": "Start at the gate.",
            "critical_success": "You find a column it forgot. It insists the money is yours.",
            "success": "It all adds up. The machine prints you a gold star.",
            "mild_success": "It adds up, apart from a button.",
            "mild_failure": "You lose your place at the door.",
            "failure": "The wind takes the middle of the roll.",
            "critical_failure": "You tear the only copy and it starts again, aloud, from the beginning.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
            "sets": {"rep": {"appliances": "+1"}},
        },
        {
            "label": "Sign it without looking",
            "description": "It has an honest face.",
            "critical_success": "Your trust moves it so much that it pays you a dividend.",
            "success": "It is delighted to have a partner.",
            "mild_success": "You've signed for a small stool.",
            "mild_failure": "You've agreed to queue on Mondays.",
            "failure": "You've been issued a season ticket to the airing cupboard.",
            "critical_failure": "You've bought several, and they aren't cheap. In fact they cost exactly everything you've got.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "critical_failure_effects": {"money": "=0"},
        },
        {
            "label": "Roll it up and praise it",
            "description": "Nobody reads these.",
            "critical_success": "It glows. Nobody has ever praised its roll before.",
            "success": "It takes the compliment and the roll.",
            "mild_success": "It asks which bit you liked best.",
            "mild_failure": "You name a bit that isn't there.",
            "failure": "It prints the accounts again, bigger.",
            "critical_failure": "You're wrapped up to the knees in receipts.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
