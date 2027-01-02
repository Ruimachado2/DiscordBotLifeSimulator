# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   bus_quiet_carriage [public_transport/quiet_carriage.py]: join_the_phone_call on a win (in 6 to 15 days)
# May book:
#   bus_gutter_queue [public_transport/gutter_queue.py]: go_and_look_at_them on a big win (in 4 to 12 days)
# --- End of story links ---

# The Gutters Are Back

EVENT = {
    "id": "bus_gutter_man",
    "after": {
        "event": "bus_quiet_carriage",
        "option": "join_the_phone_call",
        "outcome": "win",
        "in_days": [6, 15],
    },
    "once": True,
    "title": "The Gutters Are Back",
    "description": "The man from the quiet carriage has tracked you down. He's on the phone, on speaker, eating crisps.\n\n'It's the gutters,' he says. 'You're the only one who listened.'",
    "options": [
        {
            "label": "Go and look at them",
            "description": "Bring a ladder and an opinion.",
            "critical_success": "You find a tennis ball from 1987. He is overjoyed and pays you a consultant's fee.",
            "success": "You clear the leaves and are paid in notes and a multipack of crisps.",
            "mild_success": "You clear one side. He says it's the other side.",
            "mild_failure": "The leaves go down your sleeve and stay there.",
            "failure": "You pull the downpipe off. He watches you, chewing.",
            "critical_failure": "The whole gutter comes away, and the ladder, and you. The man finishes his crisps and says, 'So is that a no?'",
            "effects": {"fitness": "+S", "money": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "deadly": "Had an opinion about a gutter from the top of a ladder",
        },
        {
            "label": "Talk him through it",
            "description": "From your own sofa.",
            "critical_success": "Your instructions are so clear that he records them and cries.",
            "success": "He fixes it himself and feels ten feet tall.",
            "mild_success": "He follows every other step.",
            "mild_failure": "The crisps drown out your best advice.",
            "failure": "He puts you on hold and forgets for an hour.",
            "critical_failure": "He falls in the rain barrel and shouts your name to the whole street.",
            "effects": {"intelligence": "+S", "social": "+M"},
        },
        {
            "label": "Say you've retired from gutters",
            "description": "Kindly, and finally.",
            "critical_success": "He understands. A card arrives, signed by him and the gutter.",
            "success": "He takes it with dignity and only one more crisp.",
            "mild_success": "He asks if you do fences.",
            "mild_failure": "He rings back to check.",
            "failure": "He rings from a different number.",
            "critical_failure": "He arrives, with the gutter, on the bus.",
            "effects": {"stress": "-M"},
            "difficulty": "easy",
        },
    ],
}
