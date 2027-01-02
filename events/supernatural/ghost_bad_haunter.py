# The Worst Ghost in Britain

EVENT = {
    "id": "ghost_bad_haunter",
    "once": True,
    "title": "The Worst Ghost in Britain",
    "description": (
        "Your home is haunted. You know this because a translucent man "
        "named Gerald keeps floating into the kitchen at 3am and saying "
        '"boo" in the tone of someone asking for the Wi-Fi password.\n\n'
        "Tonight he knocked over a single teaspoon, then apologised for "
        "twenty minutes. He says if he doesn't scare someone by Friday, "
        "the Ghost Council will downgrade him to a draught."
    ),
    "options": [
        {
            "label": "Give him haunting lessons",
            "conduct": "kind",
            "text_variants": [
                {
                    "conditions": {
                        "cast": {
                            "hamster": "met",
                        },
                    },
                    "success": "This Gerald is no relation to the hamster, who has checked. After a week of training he rattles chains so well the neighbours move out.",
                    "failure": "Gerald floats through the wall, moans politely and is demoted. Gerald the hamster, who was watching, is embarrassed for the name.",
                },
            ],
            "description": "Coach Gerald to be really scary.",
            "critical_success": "Gerald becomes so terrifying the Ghost Council names him Haunter of the Year. He still dusts politely between moans. You're his guest of honour.",
            "success": "After a week of training, Gerald rattles chains so well the neighbours move out. He thanks you with a ghostly fruit basket that tastes faintly of 1874.",
            "mild_success": "Gerald manages one decent scare, on the postman. He's safe from demotion, but now rehearses his moans with you every night.",
            "mild_failure": "Gerald's big haunt is mostly rattling a spoon. The Ghost Council lets him off with a warning and a pamphlet about 'presence'.",
            "failure": 'Gerald\'s big moment arrives. He floats through the wall, trips on nothing, and moans "wooo" so politely that the Ghost Council demotes him to a mildly cold patch. He now lives in your sock drawer.',
            "critical_failure": "Gerald tries so hard he scares himself, faints through the floor and starts haunting the flat below. They complain about your ghost.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+M", "stress": "-S"},
            "standing": {"success": {"neighbours": "-1"}},
        },
        {
            "label": "Pretend to be terrified",
            "description": "Scream at the teaspoon. Make it look real.",
            "critical_success": "Your scream wakes the whole street. Gerald is promoted to Chief Spectre and sends you a thank-you card written in frost.",
            "success": "You shriek, faint onto the sofa and award yourself an imaginary acting prize. Gerald is promoted to Senior Poltergeist and finally stops visiting at 3am.",
            "mild_success": "Gerald is thrilled, but now you have to act scared of teaspoons for the rest of your life.",
            "mild_failure": "Gerald half believes you. He keeps his job, but checks on you nervously every night to see if you're still frightened.",
            "failure": "You overact so badly that Gerald realises you're faking. He sulks for a month, which mostly means sighing loudly inside the walls and dimming the lights during your favourite programmes.",
            "critical_failure": "You fake-faint so convincingly that Gerald calls an ambulance. The paramedics find nothing wrong with you, but confiscate the teaspoon.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
        },
        {
            "label": "Charge tourists to see him",
            "description": "Ghost tours, five pounds a head.",
            "critical_success": "Gerald's tours sell out for a year. He gets an agent, a fan club and a podcast. You take fifteen per cent and buy new teaspoons.",
            "success": '"Gerald\'s Gentle Haunting Experience" becomes a hit with families. He signs autographs in fog on the bathroom mirror and you make lots of money.',
            "mild_success": "The tours make a bit of money, but Gerald opens each one with a long talk about his childhood in 1820. Most people leave early.",
            "mild_failure": "Gerald appears for one tourist, who thinks it's a projector trick. You refund half of them and keep the rest for teaspoons.",
            "failure": 'The first coach party arrives and Gerald gets stage fright, hiding in the airing cupboard all evening. Forty tourists demand refunds and one leaves a review simply reading "just a cupboard".',
            "critical_failure": "Gerald panics and possesses the tour coach. It drives itself to Scarborough with forty tourists inside. All forty sue you.",
            "checks": {"social": 1, "money": 1},
            "effects": {"money": "+S", "social": "+S"},
            "money_gained": {"mild_failure": "+XS"},
        },
        {
            "label": "Introduce him to a dating app",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "manor_last_night",
                                "option": "offer_spindle_a_job_for_the_afterlife",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Gerald matches with a lady ghost Spindle knows from the big old houses. Spindle arranges the whole courtship, with correct cutlery.",
                    "failure": "Spindle reviews Gerald's profile and calls it 'common'. Gerald now moans at 3am about class.",
                },
            ],
            "description": "Maybe he's just lonely.",
            "critical_success": "Gerald finds the love of his afterlife. They wed before the Ghost Council within a month, and you're asked to do the catering.",
            "success": "Gerald matches with a sophisticated Victorian lady ghost from the library. They haunt the park together every Sunday and he's never been happier. Neither have your teaspoons.",
            "mild_success": "Gerald goes on a lovely date, then never hears from her again. A ghost has ghosted him. He seems to think that's normal and is hopeful about Thursday.",
            "mild_failure": "Gerald's date goes well until a séance at the library summons the date away. He's sad, but at least he's sad quietly now.",
            "failure": "Gerald's profile photo is just a blur, and his first date turns out to be a smoke alarm. He's heartbroken, and now he moans at 3am for emotional reasons.",
            "critical_failure": "Gerald's date is a Victorian ghost who disapproves of you. Now two ghosts moan in your kitchen at 3am, and one is judging your cutlery.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "stress": "-S"},
        },
        {
            "label": "Send him to Spindle for training",
            "description": "A proper old-fashioned apprenticeship.",
            "critical_success": "Two months at Mallowmere and Gerald glides like a professional. He's offered under-butler and cries ectoplasm on your shoulder.",
            "success": "Spindle teaches him posture, menace and spoons. Gerald passes his review with ease.",
            "mild_success": "Gerald learns a lot, mainly about cutlery.",
            "mild_failure": "Spindle sends him back with a note: 'Slouches.'",
            "failure": "Gerald breaks something with a crest on it. You pay.",
            "critical_failure": "Spindle returns him in person and stays a fortnight to complain.",
            "conditions": {
                "happened": [
                    {
                        "event": "manor_last_night",
                        "option": "offer_spindle_a_job_for_the_afterlife",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "money_lost": {
                "failure": "-S",
            },
        },
        {
            "label": "Get him a place at Sallow House",
            "key": "member_find_him_a_place_at_sallow_house",
            "description": "They're always after night staff.",
            "conditions": {"flags": ["member_vampires"]},
            "critical_success": "Lady Sallow takes to him at once. He's made Under-Footman, and she sends you a purse for the introduction.",
            "success": "He starts on Monday, carrying candles through walls. Your kitchen is yours again.",
            "mild_success": "He's taken on for weekends only. You get five quiet nights in seven.",
            "mild_failure": "He fails the interview by saying 'boo' at the wrong moment, and comes home to practise.",
            "failure": "He drops an heirloom straight through his hand. You pay for it.",
            "critical_failure": "Sallow House takes one look and sends him back with two worse ghosts.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-S"},
        },
    ],
}
