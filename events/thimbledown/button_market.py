# Thimbledown: earning and spending buttons.

EVENT = {
    "id": "thimbledown_button_market",
    "title": "Market Day in Thimbledown",
    "forms": ["miniature"],
    "place": "thimbledown",
    "description": "Stalls made of matchboxes line the square. Everything is priced in buttons: two holes for bread, four holes for boots, and the brass ones only for very serious matters.",
    "options": [
        {
            "label": "Do a day's work for buttons",
            "description": "Somebody has to milk the aphids.",
            "critical_success": "You do the work of twenty villagers and are paid with a brass button the size of your head.",
            "success": "A good day's aphid milking and a pocket full of buttons.",
            "mild_success": "You earn a few two-hole buttons and a sticky shirt.",
            "mild_failure": "The aphids don't take to you. No buttons today.",
            "failure": "You're kicked by an aphid and go home with nothing.",
            "critical_failure": "You stampede the herd through the market.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "social": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "sets": {"flags": ["pocket_buttons"]},
        },
        {
            "label": "Buy a feast for the whole square",
            "description": "Spend your buttons.",
            "critical_success": "Your raspberry feast goes down in village history. There is dancing until the glow-worms give up.",
            "success": "A single raspberry feeds everyone, and they love you for it.",
            "mild_success": "A modest crumb supper, warmly received.",
            "mild_failure": "The raspberry is past its best, and your buttons are gone.",
            "failure": "A beetle crashes the party and eats the lot.",
            "critical_failure": "You buy a yew berry by mistake. Everyone is very ill, you most of all.",
            "conditions": {"flags": ["pocket_buttons"]},
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-pocket_buttons"]},
            "failure_sets": {"flags": ["-pocket_buttons"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thimbledown_queens_second_tour",
                                "option": "guide_all_four_hundred",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "The square remembers you got four hundred ants round without losing a soul, and toasts you over a single raspberry.",
                    "failure": "Somebody asks if the ants are coming. A beetle arrives instead and eats the lot.",
                },
            ],
        },
        {
            "label": "Haggle for a thistledown coat",
            "description": "Very soft. Very fashionable.",
            "critical_success": "The tailor is so charmed that you get the coat, the hat and the boots for a smile.",
            "success": "You get a splendid coat and feel every inch of your one inch.",
            "mild_success": "You get a waistcoat. It suits you.",
            "mild_failure": "The tailor won't budge and you leave coatless.",
            "failure": "You try one on and it floats off with you in it.",
            "critical_failure": "You insult the tailor's stitching. Nobody will serve you all day.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Just have a look round",
            "description": "Window shopping, without windows.",
            "critical_success": "You find a button nobody wanted on the ground, and it turns out to be brass. Lucky you.",
            "success": "A lovely stroll among the stalls.",
            "mild_success": "You see a lot of thimbles.",
            "mild_failure": "You knock over a stall with your elbow.",
            "failure": "You knock over three stalls and apologise all afternoon.",
            "critical_failure": "You sit on the bakery.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S"},
            "critical_success_sets": {"flags": ["pocket_buttons"]},
        },
    ],
}
