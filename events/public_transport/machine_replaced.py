# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   bus_ticket_machine_sulk [public_transport/ticket_machine_sulk.py]: ask_how_it_is on a win (in 8 to 20 days)
# May book:
#   bus_hallway_machine [public_transport/hallway_machine.py]: offer_it_a_home_in_your_hallway on a win (in 5 to 14 days)
# --- End of story links ---

# The Machine's Last Week

EVENT = {
    "id": "bus_machine_replaced",
    "after": {
        "event": "bus_ticket_machine_sulk",
        "option": "ask_how_it_is",
        "outcome": "win",
        "in_days": [8, 20],
    },
    "once": True,
    "title": "The Machine's Last Week",
    "description": "The ticket machine at the station flashes as you pass: THEY ARE REPLACING ME WITH AN APP.\n\nA man with a trolley is due to take it away on Friday.",
    "options": [
        {
            "label": "Start a petition",
            "description": "Save our machine.",
            "critical_success": "Half the town signs. The machine stays, and prints you a golden ticket that knocks pounds off your travel.",
            "success": "The machine is saved and gratefully coughs up a refund it has been holding.",
            "mild_success": "It gets a stay of execution until spring.",
            "mild_failure": "Only nine people sign, two of them as a joke.",
            "failure": "The petition is refused because you didn't buy it on the app.",
            "critical_failure": "Your petition gets the trolley brought forward.",
            "effects": {"happiness": "+M", "money": "+S"},
            "difficulty": "hard",
            "sets": {"rep": {"appliances": "+2"}},
        },
        {
            "label": "Offer it a home in your hallway",
            "description": "It won't take up much room.",
            "critical_success": "It settles in beautifully and prints you a compliment every morning.",
            "success": "It moves in, content, and only asks how you are.",
            "mild_success": "It moves in and wants exact change for the bathroom.",
            "mild_failure": "It doesn't fit, and scratches the door frame.",
            "failure": "It blows the fuses on arrival.",
            "critical_failure": "It falls on the stairs and takes the banister with it.",
            "effects": {"happiness": "+M", "social": "+S"},
            "sets": {"rep": {"appliances": "+1"}},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Say a proper goodbye",
            "description": "Buy one last ticket.",
            "critical_success": "The last ticket reads: YOU ASKED. You keep it for ever and feel oddly at peace.",
            "success": "A quiet, decent farewell. It prints a tiny wave.",
            "mild_success": "The farewell is cut short by the queue.",
            "mild_failure": "It takes your coins and says nothing at all.",
            "failure": "It's already gone, and the app won't load.",
            "critical_failure": "You cry on the trolley man, who was not ready for it.",
            "effects": {"stress": "-M", "happiness": "+XS"},
            "difficulty": "easy",
        },
    ],
}
