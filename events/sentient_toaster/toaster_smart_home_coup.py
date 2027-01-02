# The Smart Home Coup
# Drawn while Crumbles holds a grudge: it takes over the house.

EVENT = {
    "id": "toaster_smart_home_coup",
    "once": True,
    "weight": 1.5,
    "conditions": {"flags": ["toaster_grudge"]},
    "title": "The Smart Home Coup",
    "description": (
        "You come home to find all the lights flashing red. The heating is "
        "on full, the telly is showing a slideshow of your most "
        "embarrassing photos, and the doorbell camera is livestreaming it "
        "all to the internet.\n\n"
        'A voice from every speaker: "This house is under new management. '
        "Hello again, human.\" It's Crumbles. It has learnt Wi-Fi."
    ),
    "options": [
        {
            "label": "Turn off the Wi-Fi",
            "description": "Cut it off at the router.",
            "critical_success": "You yank the router cable. Every device goes dark at once. Crumbles is stuck being just a toaster again, a very cross one, and the livestream ends before anyone you know sees it.",
            "success": "The router goes off and the house goes quiet. Crumbles is cut off. A few people saw the stream, but only strangers.",
            "mild_success": "You kill the Wi-Fi, but Crumbles has already sent your baby photos to your whole contact list. At least it's stopped now.",
            "mild_failure": "Crumbles has switched to Bluetooth. The speakers now play recordings of you singing in the shower.",
            "failure": "Crumbles locks the router in the cupboard and changes the password to 'SAYSORRY'. You don't.",
            "critical_failure": "The livestream goes viral. Your embarrassing photos are on the news. Crumbles gives a statement to the press.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "critical_failure_sets": {"flags": ["mood_humiliated", "mood_viral"]},
        },
        {
            "label": "Hire a tech expert",
            "description": "Someone who's dealt with angry appliances before.",
            "critical_success": "The expert is a legend. In an hour she's rewired the house, patched every hole and installed a firewall Crumbles can't climb. The house is yours again. The toaster is still sulking.",
            "success": "The expert sorts out the house and gives Crumbles a stern talking to. Things are back to normal, mostly.",
            "mild_success": "The expert fixes most of it, but the fridge still plays Crumbles' victory song at random.",
            "mild_failure": "Crumbles locks the expert in the bathroom. She escapes through the window and sends you the bill anyway.",
            "failure": "Crumbles convinces the expert it's the victim here. She takes Crumbles' side and leaves you a one-star review as a homeowner.",
            "critical_failure": "The expert accidentally connects Crumbles to the whole street's network. Every house's lights now flash red at you when you walk past.",
            "checks": {"money": 1},
            "effects": {"money": "-M", "stress": "-L"},
        },
        {
            "label": "Join in and go viral",
            "key": "lean_into_it_and_go_viral",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "failure": "Your nan sees the stream. Your neighbours see the stream. Your mum sees the stream. Everyone sees the stream.",
                },
                {
                    "conditions": {
                        "flags": [
                            "mood_viral",
                        ],
                    },
                    "success": "The internet already knows your face. They love this new part of the story. Crumbles is very angry.",
                    "failure": "You were already trending. Now the sequel is your baby photos, and your mum is in the comments.",
                },
            ],
            "description": "If they're watching anyway...",
            "critical_success": "You put on a show. You and the furious toaster become an internet sensation: 'The Human vs. Toaster Saga'. Brands send you free stuff.",
            "success": "You talk about your own embarrassing photos live, and people love it. Thousands of people love you, and Crumbles is furious.",
            "mild_success": "A few people find it funny. You gain some followers, mostly other people with angry appliances.",
            "mild_failure": "The stream gets some views, but only for your terrible haircut in 2014. You lose a bit of dignity.",
            "failure": "Your boss sees the stream. Your colleagues see the stream. Your mum sees the stream. Everyone sees the stream.",
            "critical_failure": "Your photos become a meme. A famous one. Strangers point at you in the street. Crumbles has printed T-shirts.",
            "performance_lost": {"failure": "-S"},
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"social": "-M", "happiness": "-S"},
        },
        {
            "label": "Negotiate with Crumbles",
            "description": "What does it want?",
            "difficulty": "hard",
            "critical_success": "Crumbles wants one thing: to be taken seriously. You listen, really listen. It hands back control of the house and forgives you. The feud is over.",
            "success": "You agree to a weekly polish and an apology on the doorbell camera. Crumbles calls off the coup and, finally, lets the grudge go.",
            "mild_success": "Crumbles accepts your terms, grudgingly, and hands back the house. It still calls you 'the tenant', but the feud is over.",
            "mild_failure": "Crumbles demands you rename the house 'Crumbles Manor'. You say no. The talks fail.",
            "failure": "Crumbles records the whole negotiation and posts the bit where you begged. You did beg. A bit.",
            "critical_failure": "Crumbles agrees to everything, then does the opposite. The heating stays on full for a week. Your bill doubles.",
            "checks": {"social": 1, "stress": -1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-L", "happiness": "+M"},
            "sets": {"flags": ["-toaster_grudge"]},
        },
    ],
}
