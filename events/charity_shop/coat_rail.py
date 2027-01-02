# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   thrift_coat_note [charity_shop/coat_note.py]: buy_the_coat on a win (in 2 to 4 days)
# --- End of story links ---

# The Coat with the Deep Pockets

EVENT = {
    "id": "thrift_coat_rail",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Coat with the Deep Pockets",
    "description": "There is always a long tweed coat at the back of the charity shop. This one has at least nine pockets, and one of them appears to be buttoned from the inside.",
    "options": [
        {
            "label": "Buy the coat",
            "description": "Nine pockets. Think of the possibilities.",
            "critical_success": "You buy it and find a banknote in every pocket but the buttoned one. You leave that one be.",
            "success": "You buy it, and look like someone who solves murders.",
            "mild_success": "You buy it. It's a bit long, and you hoover the pavement on the way home.",
            "mild_failure": "You buy it, and find at home that it smells strongly of someone's fish.",
            "failure": "The coat takes you three tries to get on, and you pull down the rail in the struggle.",
            "critical_failure": "You get stuck in it in the changing room and have to be cut free. You pay for the damage.",
            "effects": {"money": "-S", "happiness": "+M"},
            "checks": {"happiness": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_coat_note",
                                "option": "take_the_coat_back_to_the_shop",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "It's the same coat. You buy it again, and it settles on your shoulders as if it had been waiting.",
                    "failure": "It's the same coat, and it hasn't forgiven you for taking it back. It takes three tries to get on, and down comes the rail.",
                }
            ],
        },
        {
            "label": "Search the pockets first",
            "description": "Purely for quality control.",
            "critical_success": "You find an old ring, hand it in, and the grateful owner sends a generous reward.",
            "success": "You find a ticket stub, a mint and a lovely sense of mystery.",
            "mild_success": "You find a very old tissue.",
            "mild_failure": "One pocket is full of birdseed. All of it is now in your shoe.",
            "failure": "The volunteer sees your arm deep in the pocket and watches you for the rest of your visit.",
            "critical_failure": "Something in the buttoned pocket squeezes your hand. You leave without your dignity or a glove.",
            "effects": {"intelligence": "+XS", "happiness": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Try it on and show off",
            "key": "try_it_on_and_swagger",
            "description": "Give the shop a show.",
            "critical_success": "A man who looks for models for knitting patterns is there. You're photographed, paid and praised.",
            "success": "You look magnificent. Two customers applaud.",
            "mild_success": "You look nearly magnificent, from the front.",
            "mild_failure": "You walk proudly into the shelf of old ornaments.",
            "failure": "A woman asks you where the gas meter is, taking you for the man who reads it.",
            "critical_failure": "You turn round dramatically and knock a whole shelf of china figures to the floor.",
            "effects": {"social": "+S", "happiness": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
