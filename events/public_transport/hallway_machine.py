# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   bus_machine_replaced [public_transport/machine_replaced.py]: offer_it_a_home_in_your_hallway on a win (in 5 to 14 days)
# May book:
#   bus_machine_accounts [public_transport/machine_accounts.py]: let_it_trade on a win (in 6 to 14 days)
# --- End of story links ---

# Tickets in the Hallway

EVENT = {
    "id": "bus_hallway_machine",
    "after": {
        "event": "bus_machine_replaced",
        "option": "offer_it_a_home_in_your_hallway",
        "outcome": "win",
        "in_days": [5, 14],
    },
    "once": True,
    "title": "Tickets in the Hallway",
    "description": "The ticket machine has settled in. This morning it charged a visitor for a day "
    "return to your kitchen, and there is now a small queue on the path.",
    "options": [
        {
            "label": "Let it trade",
            "description": "A machine needs a purpose.",
            "critical_success": "The queue is delighted to pay. The machine hands you the "
            "takings and prints you a heart.",
            "success": "A nice little income, and the machine has never been happier.",
            "mild_success": "Takings are mostly buttons.",
            "mild_failure": "It refunds everybody, out of your own pocket.",
            "failure": "A visitor demands a timetable for the stairs.",
            "critical_failure": "It sells your own front door as a season ticket.",
            "checks": {"social": 1},
            "effects": {"money": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"mild_failure": "-XS", "critical_failure": -240},
            "sets": {"rep": {"appliances": "+1"}},
            "critical_failure_effects": {"stress": 30},
        },
        {
            "label": "Have a quiet word",
            "description": "House rules.",
            "critical_success": "You talk late into the night. It agrees to charge only people "
            "you don't like.",
            "success": "It agrees: family and friends travel free.",
            "mild_success": "Free before ten, it says.",
            "mild_failure": "It listens, then charges you for the chat.",
            "failure": "It sulks and prints nothing but the word FINE.",
            "critical_failure": "It announces a strike and blocks the hallway.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Buy a ticket yourself",
            "description": "Show willing.",
            "critical_success": "It prints: FOR YOU, ALWAYS FREE, and returns your coins with "
            "interest.",
            "success": "You travel to the kitchen in great style.",
            "mild_success": "Your ticket is only for toast at quiet times.",
            "mild_failure": "It gives no change.",
            "failure": "It says your ticket is not valid on the landing.",
            "critical_failure": "It keeps your card and will not discuss it.",
            "effects": {"happiness": "+M"},
            "difficulty": "easy",
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}
