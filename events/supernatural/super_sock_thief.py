# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   super_socks_darned [supernatural/socks_darned.py]: leave_a_thank_you_note on a win (in 4 to 14 days)
# --- End of story links ---

# The Sock Collector

EVENT = {
    "id": "super_sock_thief",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Sock Collector",
    "description": (
        "Every odd sock you've ever lost has turned up in a neat pile at "
        "the foot of your bed. There are forty-three. Something has "
        "arranged them by colour, with the stripy ones at the back.\n\n"
        "A very small note says: 'Sorted. You're welcome.'"
    ),
    "options": [
        {
            "label": "Try to find the pairs",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pet_sock_hoard",
                            }
                        ],
                    },
                    "success": "Some of these have tooth marks. The collector has clearly raided the old pet hoard behind the sofa. You make eleven pairs and feel a rush of happiness.",
                    "failure": "None match. Several are still damp from the furry dragon's hoard, and you give up.",
                },
            ],
            "description": "Maybe a miracle will happen.",
            "critical_success": "Every single sock finds its pair, and the leftover one is a perfect mate for the one on your foot. You feel unusually complete.",
            "success": "You make eleven pairs and feel a rush of happiness. Your drawer has never looked so good.",
            "mild_success": "You match six pairs and the rest go in a sad little basket. It is still a good result.",
            "mild_failure": "You match two pairs and then the rest begin to look the same. You lose an hour and a bit of patience.",
            "failure": "None of them match. Each one is mysteriously a few millimetres different, and you start to take it personally.",
            "critical_failure": "You find a perfect pair but they are on the wrong feet, and the rest of the day you walk like a very small crab.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Leave a thank-you note",
            "description": "Manners cost nothing.",
            "critical_success": "The next morning your sock drawer is full of matched pairs, with a sweet in each. The collector really knows how to be nice.",
            "success": "A reply appears: 'No bother'. Your socks stay put for months and you feel oddly looked after.",
            "mild_success": "The note vanishes and a single sock appears on your pillow. It might be a thank-you.",
            "mild_failure": "The note is returned with a few grammar corrections. You feel judged by an unseen thing.",
            "failure": "The note comes back covered in drawings of tiny socks, and it gives you slightly strange dreams.",
            "critical_failure": "The collector takes the thanks as a request, and for a week it brings you more socks, none of them yours.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
        {
            "label": "Donate the socks to a charity shop",
            "conduct": "kind",
            "description": "Somebody out there is missing one.",
            "critical_success": "The shop assistant sorts them in a flash, a local person finds both halves of a pair they lost twenty years ago and tells the paper. You get a lovely round of applause.",
            "success": "The shop takes the bag with a smile and says it's the best donation this month. You walk home a little lighter.",
            "mild_success": "The shop takes the socks, though they put them in the 'miscellaneous' bin. At least you meant well.",
            "mild_failure": "The shop politely asks if you'd stop leaving bags of strange socks at the door. You hadn't, until today.",
            "failure": "The bag comes back that night, tidier, and it has a small 'no thank you' note on top.",
            "critical_failure": "The charity shop's whole stock turns out to be odd socks the next day, and you are blamed. You pay a small fine for the confusion.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "money": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wx_black_ice",
                                "option": "put_socks_over_your_shoes",
                                "outcome": "critical_success",
                            }
                        ]
                    },
                    "success": "Since you started wearing socks over your shoes, odd ones are popular. The shop says it's the best donation this month.",
                    "mild_success": "The shop keeps them for the next icy morning.",
                },
            ],
        },
        {
            "label": "Wear them all at once",
            "description": "Every one. As many layers as will fit.",
            "critical_success": "You look so fabulously ridiculous that a stranger asks to take a photo and a passing busker writes a short song. You are warm, and a legend.",
            "success": "Your feet have never been so warm and you gain a nickname at work. It sticks.",
            "mild_success": "You manage fourteen layers before the shoes won't fit. It's very comfortable and you shuffle around the house like a happy pillow.",
            "mild_failure": "You wear twenty layers, and then can't bend your knees to take them off. You need rescuing by a friend.",
            "failure": "Your feet get so hot you have to cool them in the bath, and you lose a few of the socks down the plughole.",
            "critical_failure": "The socks fuse together and you are stuck in a single giant foot-shaped lump until the evening. You miss a good bit of the day.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "success": "Your feet have never been so warm and you gain a nickname at the shop. It sticks.",
                }
            ],
            "checks": {"health": 1, "fitness": 1},
            "effects": {"happiness": "+M", "stress": "+XS"},
        },
    ],
}
