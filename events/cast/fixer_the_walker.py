# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_fixer_extra_room [cast/fixer_extra_room.py]: rent_it_out on a win (in 8 to 20 days)
# --- End of story links ---

# The lodger from the extra room comes back with a problem.

EVENT = {
    "id": "cast_fixer_the_walker",
    "title": "Your Lodger From the Hills",
    "conditions": {
        "cast": {
            "fixer": "met",
        },
        "living": "own_place",
    },
    "after": {
        "event": "cast_fixer_extra_room",
        "option": "rent_it_out",
        "outcome": "win",
        "in_days": [
            8,
            20,
        ],
    },
    "once": True,
    "description": "There's a knock from inside the cupboard. The walker who rented your extra room is back from the hills, politely, with mud to the knees and a sheep on a length of string. 'Might we both stay?' they ask.",
    "options": [
        {
            "label": "Welcome them both",
            "description": "The sheep seems house-trained. Seems.",
            "critical_success": "They stay a week, clean everything and leave a bag of good money on the pillow. The sheep bows.",
            "success": "A quiet, woolly, very restful stay, paid for in full.",
            "mild_success": "They pay in cheese. It's good cheese.",
            "mild_failure": "The sheep eats a curtain.",
            "failure": "They leave in the night owing for the week.",
            "critical_failure": "The sheep's relatives follow. You pay to have the carpet replaced.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+L",
                "success": "+M",
                "mild_success": "+XS",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
        },
        {
            "label": "Go walking with them",
            "description": "Take better socks this time.",
            "critical_success": "They show you a waterfall with no name and you come home feeling newly made.",
            "success": "A long, muddy, marvellous day. The cupboard is right where you left it.",
            "mild_success": "You get as far as a stile.",
            "mild_failure": "Your boots let in the whole hillside.",
            "failure": "The sheep leads. This was a mistake.",
            "critical_failure": "You're lost until dawn and come out through somebody else's cupboard.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "health": "-S",
            },
        },
        {
            "label": "Fetch {fixer}",
            "description": "She made the hole. She can manage what comes out.",
            "critical_success": "{fixer} fits a second door, a porch and a tiny bell. Now everyone rings first, and she won't charge a penny.",
            "success": "She puts a latch on the hill side. Order is restored.",
            "mild_success": "She fits a cat flap, which the sheep respects.",
            "mild_failure": "She mends the door and it now only opens for sheep.",
            "failure": "She makes the room bigger. It's mostly hill now.",
            "critical_failure": "She mends it so hard that your own shelves are now in the hills, and bills you for the fetching.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "cast": {
                    "fixer": "+1",
                },
            },
        },
    ],
}
