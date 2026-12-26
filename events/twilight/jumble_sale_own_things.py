# The Jumble Sale

EVENT = {
    "id": "twilight_jumble_sale",
    "stages": ["senior"],
    "title": "Your Own Things at the Jumble Sale",
    "description": (
        "The church hall jumble sale is in full swing. You are browsing the second-hand books when you notice a table of familiar things: your teapot, your slippers and a framed photo of your younger self.\n\n"
        "Someone has been very helpful with the house clearance."
    ),
    "options": [
        {
            "label": "Buy it all back",
            "description": "At jumble sale prices.",
            "critical_success": "You buy everything for two pounds, and the stallholder throws in a cake. The teapot, in fact, was worth more than that.",
            "success": "A fair price for your own things. You carry it all home in a shopping trolley.",
            "mild_success": "You buy the teapot and the picture, and leave the slippers.",
            "mild_failure": "The prices have gone up since you arrived. You buy the picture only.",
            "failure": "A rival bidder snaps up the teapot. You are devastated.",
            "critical_failure": "The picture is sold to a man who says it matches his sofa. He will not discuss it.",
            "checks": {"money": 1},
            "effects": {"happiness": "+S", "money": "-XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Find out who donated them",
            "description": "A quiet word with the organiser.",
            "critical_success": "It was a well-meaning neighbour, who apologises. You are handed back everything, and a hug.",
            "success": "Someone you know owns up. It is an awkward chat, but the things come home.",
            "mild_success": "You get half the story and half the things back.",
            "mild_failure": "The organiser does not know. A very long conversation about the tombola follows.",
            "failure": "The organiser says it was you who donated them. You do not remember that at all.",
            "critical_failure": "The organiser shows you a signed form. It is your own signature, and it is very sloppy.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+S", "stress": "-XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Let it go and buy a cake",
            "description": "Things are only things.",
            "critical_success": "The cake is excellent, the sun is out, and you feel light as a feather. You win a raffle prize on the way out.",
            "success": "You enjoy a slice of Victoria sponge, and let the past be. It is quite freeing.",
            "mild_success": "The cake is a little dry, but the company is lovely.",
            "mild_failure": "The cake is gone, and so is the tea. Only the jumble is left.",
            "failure": "You buy a cake and see your slippers on a stranger. It is very sad.",
            "critical_failure": "You see your teapot being bought by someone you dislike. You go home and eat the cake alone.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Pretend they are nothing to do with you",
            "description": "A very quiet browse.",
            "critical_success": "Nobody notices you at all. You end up with a rare book and a free coffee.",
            "success": "You walk straight past, and nobody is any the wiser.",
            "mild_success": "You browse the books in peace, but your eyes keep drifting to the teapot.",
            "mild_failure": "A neighbour says 'Isn't that your teapot?' loudly.",
            "failure": "A neighbour says 'Isn't that your teapot?' even more loudly.",
            "critical_failure": "The whole hall learns it is your teapot. You are given a round of applause out of pity.",
            "checks": {"social": 1},
            "effects": {"stress": "-XS", "happiness": "+XS"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
