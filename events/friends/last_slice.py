# The Last Slice

EVENT = {
    "id": "friend_last_slice",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Last Slice",
    "description": (
        "There is one slice of pizza left. Four of you are staring at it. Nobody has spoken for a full minute.\n\nIt has gone cold. It has gone past cold. It is now about much more than pizza."
    ),
    "options": [
        {
            "label": "Offer it to someone else",
            "text_variants": [
                {
                    "conditions": {"flags": ["goose_lodger"]},
                    "success": "You offer it round. Nobody takes it, so it goes home in a napkin for your lodger, who has been waiting up.",
                    "failure": "Three people say 'if you're sure' and you admit it's promised to a goose. That takes some explaining.",
                }
            ],
            "description": "Being polite is a way to win.",
            "critical_success": "Everybody insists you take it. You do, very politely, and the table claps for your modesty.",
            "success": "Everyone is so polite for so long that you all go home hungry, feeling very good about yourselves.",
            "mild_success": "Someone takes it, thanks you warmly and later buys you chips.",
            "mild_failure": "You offer it, they accept at once, and you realise you were hoping they wouldn't.",
            "failure": "You offer it and three people say 'if you're sure' at the same time. You were not sure.",
            "critical_failure": "You offer it and it goes to the person who ordered the pizza and has not paid for it either.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
        },
        {
            "label": "Rock, paper, scissors",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "friend_last_slice",
                                "option": "rock_paper_scissors",
                                "outcome": "failure",
                            }
                        ]
                    },
                    "success": "You remember exactly who always throws scissors. You win, and the slice is delicious.",
                    "failure": "Scissors again, six rounds, the same as last time. The same person storms off with the box.",
                }
            ],
            "description": "Settle it like grown-ups.",
            "critical_success": "You win seven rounds in a row and the others demand a recount. It's the best game of rock, paper, scissors in history.",
            "success": "You win it fair and square. The slice is delicious, and warm with victory.",
            "mild_success": "You win the first round but lose the second, and the third does not count because someone sneezed.",
            "mild_failure": "You lose to a person who says 'paper' before every throw and then throws paper.",
            "failure": "Everyone throws scissors for six rounds. Somebody storms off with the pizza box.",
            "critical_failure": "You throw rock at a table of paper. The slice goes to someone who doesn't even like pizza.",
            "checks": {"happiness": 1, "social": 1},
            "failure_effects": {"stress": 15},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Cut it into four",
            "description": "Fairness. Mathematics. Crumbs.",
            "critical_success": "You cut four exact quarters with a butter knife and surgical calm. Someone cries, and not about the pizza.",
            "success": "The slices are almost equal. Someone swaps a bit of pepperoni and everyone leaves happy.",
            "mild_success": "The cuts are a little wonky. Somebody gets mostly crust and says it's fine in a voice that isn't.",
            "mild_failure": "One slice is bigger and there's a long discussion about whose it is. It takes longer than the pizza ever did.",
            "failure": "The slice collapses into a puddle of cheese. You all stare at it like a stain on the carpet.",
            "critical_failure": "You cut the slice, the box and the table. The table is not yours.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Eat it immediately",
            "description": "No speech. No mercy.",
            "critical_success": "You eat it in one bite. Silence. Then slow, reluctant applause. You are feared and respected in equal measure.",
            "success": "You eat it. People are cross but secretly impressed, and nobody mentions it again.",
            "mild_success": "You eat it. A few eyes narrow, but the pizza was cold anyway.",
            "mild_failure": "You eat it, but too slowly. Everyone watches every chew.",
            "failure": "You choke slightly, and the table pats your back in a way that feels a little like revenge.",
            "critical_failure": "It turns out the slice was someone's dinner for tomorrow. They'd put their name on it. In tiny writing.",
            "checks": {"stress": -1},
            "failure_effects": {"social": "-M"},
            "effects": {"happiness": "+L", "social": "-S"},
        },
        {
            "label": "Bake a fresh one from scratch",
            "description": "A master baker does not fight over crusts.",
            "conditions": {"experiences": ["master_baker"]},
            "critical_success": "Twenty minutes later there is a whole pizza, better than the bought one. Your friends openly weep.",
            "success": "Fresh pizza for all. The cold slice is no longer needed.",
            "mild_success": "The dough needs longer, but it's eaten with enthusiasm.",
            "mild_failure": "By the time the dough is ready, everyone has gone home.",
            "failure": "You use icing sugar for flour. It is certainly a pizza.",
            "critical_failure": "The oven catches. The cold slice is the only thing saved.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
