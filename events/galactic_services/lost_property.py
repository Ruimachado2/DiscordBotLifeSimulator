# Galactic Services: the lost property office (a nod to alien_lost_property_glove).

EVENT = {
    "id": "services_lost_property",
    "title": "Lost Property",
    "place": "galactic_services",
    "weight": 2,
    "description": (
        "The lost property office is a whole floor. There are shoes, umbrellas, a tuba "
        "and what you think is a small planet in a carrier bag. A very bored clerk sits "
        "behind a counter with a sign: 'IF IT'S YOURS, IT'S HERE. IF IT'S NOT, IT'S "
        "ALSO HERE.'\n\n"
        "Behind them, on a shelf, there's a label that says 'EARTHLING (ONE)'. It's "
        "empty. It looks like somebody's been taken out."
    ),
    "options": [
        {
            "label": "Ask if anyone has handed you in",
            "description": "It's a long shot. You are, after all, a lost item.",
            "critical_success": "The clerk checks the shelf, and finds a ticket with your name on it. It's a seat on the shuttle, which is the same seat everyone else gets, but it's got your name on it. You feel, for once, expected.",
            "success": "The clerk finds your details in the system. They're surprisingly good, and you get a complimentary mug.",
            "mild_success": "The clerk finds something with your name on it. It's a spare sock. It's yours, though.",
            "mild_failure": "The clerk says you've been 'claimed' by someone else. They don't say who.",
            "failure": "The clerk says you're 'in transit' and sends you to a waiting area. It's the same waiting area.",
            "critical_failure": "The clerk labels you, ties a luggage tag to your arm and puts you on a shelf. It's an hour before anyone notices.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Rummage in the glove drawer",
            "description": "There are a lot of single gloves, and some are very large.",
            "critical_success": "You find a glove that fits perfectly, and that, when you put it on, gives you the ability to pick up anything. It's rather good.",
            "success": "You find a pair of warm, soft gloves. They're yours now. Nobody has claimed them in 900 years.",
            "mild_success": "You find a glove. It's a bit big, but it's warm.",
            "mild_failure": "You find a glove that's still occupied. It's a handshake you'll never forget.",
            "failure": "A glove tries to hold your hand, and won't let go. It's very sweet. It's also quite firm.",
            "critical_failure": "A glove gets into your pocket, and starts making friends. Now there are two.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "alien_lost_property_glove"}]},
                    "success": "The drawer is full of seven-fingered left gloves. One looks very like the one from the bus stop, and it waves. You find a warm, soft pair in your own size beneath it.",
                    "failure": "A seven-fingered glove recognises you from the bus stop, takes your hand and won't let go.",
                }
            ],
        },
        {
            "label": "Help the clerk with the backlog",
            "conduct": "kind",
            "description": "They're clearly overworked, and you're clearly not busy.",
            "critical_success": "You clear the backlog in an afternoon. The clerk is moved to tears and promotes you to Assistant Deputy Clerk. It comes with a lanyard and a very small badge.",
            "success": "You sort a mountain of umbrellas into piles. The clerk says it's the first time anyone's been useful since 1923.",
            "mild_success": "You sort a few umbrellas. The clerk says 'thanks', and means about half of it.",
            "mild_failure": "You mix up two shelves. The clerk says it's the worst thing that's happened all week.",
            "failure": "You file a tuba under 'Fruit'. The tuba is not happy.",
            "critical_failure": "You file the clerk under 'Lost'. It takes them an hour to get out.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+S", "happiness": "+S", "money": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Just look at the little planet",
            "description": "It's in a carrier bag. It has a tiny moon. It might wave.",
            "critical_success": "The planet waves. A very small voice says 'hello, friend'. It's been waiting there for years, and you're the first to say hello back.",
            "success": "You hold the carrier bag up and watch a tiny sunrise. It's the loveliest thing you've seen all week.",
            "mild_success": "You watch for a few minutes. Nothing happens, but it's very restful.",
            "mild_failure": "A tiny rain cloud rains on you. It's quite cold.",
            "failure": "A tiny volcano erupts. It's a small eruption, but it's very hot, and it's on your sleeve.",
            "critical_failure": "The planet starts a war with the tuba. It's a very small war. You're caught in the middle.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
        },
    ],
}
