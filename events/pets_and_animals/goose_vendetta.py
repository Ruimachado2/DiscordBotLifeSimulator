# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pet_goose_peace_dinner [pets_and_animals/goose_peace_dinner.py]: offer_a_peace_loaf on a win (in 5 to 15 days), if its conditions hold
# --- End of story links ---

# The Goose Remembers

EVENT = {
    "id": "pet_goose_vendetta",
    "faction": "geese",
    "title": "The Goose Remembers",
    "description": (
        "Last week you accidentally stepped on a bread roll at the park. A large goose saw it happen. Since then it has followed you to the park gates, to the shops and, somehow, onto the bus.\n\nThis morning it was sitting on your front gate, holding your keys in its beak and staring right at you."
    ),
    "options": [
        {
            "label": "Offer a loaf to make peace",
            "key": "offer_a_peace_loaf",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_success": "The goose accepts the loaf, returns your keys polished, and now escorts you everywhere, hissing at anyone who looks at you funny.",
                },
                {
                    "conditions": {
                        "flags": ["item_goose_crown"],
                    },
                    "success": "The goose sees the goose crown poking out of your bag, drops your keys at once and backs away, bowing. That settles that.",
                    "failure": "The goose takes the loaf AND the keys. It does not care about your crown. This one does not like kings or queens.",
                },
            ],
            "description": "A full sourdough. Seeded. The good stuff.",
            "critical_success": "The goose accepts the loaf, returns your keys polished, and now escorts you to work every morning, hissing at anyone who looks at you funny.",
            "success": "The goose accepts the loaf, drops your keys and gives a single respectful honk. The feud is over. You are now on its Christmas card list.",
            "mild_success": "The goose takes the loaf and drops most of your keys, but keeps the shed key, just in case. Peace, of a sort.",
            "mild_failure": "The goose eats the loaf, honks once and stays on the gate. You only get your keys back when it falls asleep three hours later.",
            "failure": "The goose takes the loaf AND the keys and waddles into the pond. You watch your keys sink while it eats your bread in front of you.",
            "critical_failure": "The goose takes the loaf as an insult, hisses for a full minute and summons the rest of the pond. They eat your doormat.",
            "checks": {"social": 1, "happiness": 1},
            "money_lost": {"critical_failure": "-S", "failure": "-XS"},
            "effects": {"happiness": "+M", "stress": "-M"},
            "sets": {"flags": ["-wanted_geese"]},
        },
        {
            "label": "Challenge it to a fight",
            "key": "challenge_it_to_a_duel",
            "description": "Dawn. The park. Bring a helper.",
            "critical_success": "You win so magnificently the goose bows, hands over its pond and offers lifelong loyalty. The park crowns you its ruler, with a crown made of reeds.",
            "success": "You stand your ground and flap your arms majestically. The goose, deeply impressed, bows out. Passers-by applaud.",
            "mild_success": "You win, but the goose lands one last peck on your bottom as it leaves. The crowd cheers, winces, then cheers again.",
            "mild_failure": "You hold your ground for ten glorious seconds before the goose gets you in the shin. You limp home, but at least it dropped your keys.",
            "failure": "The goose's helper turns out to be fourteen more geese. You are chased across half the county and onto the local news.",
            "critical_failure": "The goose flings you into the pond, stands on your back and honks for the cameras. You spend a week in a neck brace and a month avoiding bread.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"social": "+M", "happiness": "+M", "stress": "+S"},
            "failure_effects": {"health": -30, "happiness": -15},
            "deadly": "Lost a duel at dawn to a goose",
        },
        {
            "label": "Hire a goose lawyer",
            "description": "Settle this the civilised way.",
            "critical_success": "Reginald wins a very important case. The goose must return your keys, say sorry in public and wear a tiny sign saying 'I was wrong'.",
            "success": "Your lawyer, a very serious swan named Reginald, makes a deal: you get your keys, and the goose may visit your garden at weekends.",
            "mild_success": "Reginald gets your keys back, but the goose wins garden access on Sundays. And bank holidays. And whenever it fancies.",
            "mild_failure": "The court rules a draw: you keep your home, the goose keeps the keys. Every morning you have to knock at the pond to borrow them.",
            "failure": "Reginald changes sides halfway through the case. You now have to pay the goose, in crumpets, every month, for life.",
            "critical_failure": "Reginald turns out to be married to the goose. The judge, also a goose, finds you guilty of bread crimes and takes your shoes.",
            "checks": {"money": 1, "intelligence": 1},
            "effects": {"stress": "-M", "intelligence": "+S", "money": "-S"},
        },
        {
            "label": "Move to another town",
            "description": "Start fresh. New name. No geese. See how long you last.",
            "critical_success": "Your new town is a goose-free paradise with an excellent bakery. You only come home when word reaches you that the goose has started a new feud with a postbox.",
            "success": "You live quietly two towns over for a fortnight. The air is peaceful. Not a feather in sight. When you get homesick and come back, the gate is empty.",
            "mild_success": "The new town is lovely, although now and then you hear a distant honk on the wind. Probably nothing. You go home after a week, to be sure.",
            "mild_failure": "The goose doesn't follow you, but it sends a postcard. It just says 'soon'. You keep the curtains shut for a week, then go home, where at least you know the bushes.",
            "failure": "You open the door of your rented room. The goose is already inside, sitting on the bed, eating your welcome basket. You share a very quiet bus home.",
            "critical_failure": "The goose not only finds you, it gets elected to the council there and gives permission to dig a pond in your rented room. You're home by the weekend.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L", "happiness": "+S"},
        },
    ],
}
