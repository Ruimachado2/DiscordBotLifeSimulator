# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   flumpania_airport_desk [flumpania/airport_desk.py]: buy_a_ticket_home, stow_away_in_the_turnip_cargo on a win (in 4 to 12 days)
#   flumpania_visa [flumpania/visa.py]: fly_home (in 4 to 12 days)
# --- End of story links ---

# Follows getting home from Flumpania (the airport desk or the visa): the Duchy hasn't forgotten.

EVENT = {
    "id": "flumpania_parcel_home",
    "title": "A Parcel With a Turnip Stamp",
    "description": "It's been a little while since Flumpania. You'd nearly stopped saying 'soup' to people in shops. Then a parcel arrives, smelling strongly of goat, with a turnip stamp and a label in one word, written three times with three different eyebrows.",
    "once": True,
    "after": [
        {
            "event": "flumpania_airport_desk",
            "outcome": "win",
            "in_days": [4, 12],
            "option": "buy_a_ticket_home",
        },
        {
            "event": "flumpania_airport_desk",
            "outcome": "win",
            "in_days": [4, 12],
            "option": "stow_away_in_the_turnip_cargo",
        },
        {"event": "flumpania_visa", "outcome": "any", "in_days": [4, 12], "option": "fly_home"},
    ],
    "options": [
        {
            "label": "Open it at once",
            "description": "What's the worst a turnip stamp can do?",
            "critical_success": "Inside: the goat's bell, a flask of the Royal Soup that stays hot for ever, and a letter from the swan that says, as near as anyone can tell, 'you were all right'.",
            "success": "A jar of soup and a drawing of you, done by a duck. You feel oddly homesick for a place you couldn't wait to leave.",
            "mild_success": "It's soup. It has been in the post for a week.",
            "mild_failure": "A very small swan feather and a bill for the postage.",
            "failure": "Something in it hisses. You keep it in the shed.",
            "critical_failure": "It's the goat's laundry. There is so much of it.",
            "effects": {"happiness": "+L"},
            "checks": {"health": 1},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Write back",
            "description": "It's only polite.",
            "critical_success": "Your letter is read aloud from the palace gate. Flumpania names a puddle after you and a neighbour asks who on earth you know.",
            "success": "You send biscuits. A postcard comes back: a turnip, looking pleased.",
            "mild_success": "You write 'soup'. You're fairly sure you spelled it right.",
            "mild_failure": "Your eyebrows don't come across on paper. They think you're cross.",
            "failure": "You accidentally decline an invitation to something with a crown.",
            "critical_failure": "You declare a small war by post. It takes three letters to call it off.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+XS"},
            "text_variants": [
                {
                    "conditions": {"flags": ["speaks_flumpanian"]},
                    "success": "You write back using all three words, with eyebrows drawn at the side. A postcard comes back at once: a turnip, looking very impressed.",
                    "mild_success": "Your grammar is rusty, but 'soup' is 'soup'. They seem pleased.",
                    "failure": "One wrongly drawn eyebrow and you've accidentally declined an invitation to something with a crown.",
                }
            ],
        },
        {
            "label": "Mark it 'return to sender'",
            "description": "That chapter is closed.",
            "critical_success": "It goes back, and a week later a cheque arrives: unclaimed wages from the Ministry of Important Things.",
            "success": "Off it goes. You have a quiet evening and some bread, on purpose.",
            "mild_success": "It goes back, but the smell stays.",
            "mild_failure": "The postman wants to know why you're sending him a goat smell.",
            "failure": "It comes back marked 'no'.",
            "critical_failure": "A duck in a tiny hat delivers it by hand, and waits while you open it, looking hurt.",
            "effects": {"stress": "-M"},
            "money_gained": {"critical_success": "+S"},
            "checks": {"stress": -1},
            "failure_effects": {"stress": "+XS", "happiness": "-S"},
        },
    ],
}
