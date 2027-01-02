# The Vet Appointment
# Someone has booked you in at the vet. Possibly your mum.

EVENT = {
    "id": "wolf_vet_appointment",
    "forms": ["werewolf"],
    "title": "The Vet Appointment",
    "description": (
        "A letter arrives: 'Reminder: annual check-up and worming tablet, Tuesday 10am.' It's from the vet. It's addressed to you.\n\nYour mum, when asked, swears she has no idea how that happened. She sounds like she's hiding something."
    ),
    "options": [
        {
            "label": "Go to the appointment",
            "description": "Might as well get your jabs.",
            "critical_success": "The vet gives you a clean bill of health, a biscuit and a 'Good Boy' sticker. Secretly, you've never been prouder.",
            "success": "A thorough check-up. Your coat is glossy, your teeth are excellent and your fleas are gone.",
            "mild_success": "You're healthy, but the vet insists on clipping your nails. You whimper. Only a little.",
            "mild_failure": "You sit in the waiting room next to a cat. It's a long, tense hour for everyone.",
            "failure": "The vet takes your temperature in the traditional way. You will never speak of it.",
            "critical_failure": "You leave in a cone of shame. You have to wear it for a week, including at work.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "You leave in a cone of shame. You have to wear it for a week, including to your cousin's wedding.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "wolf_cure", "option": "ask_your_vet", "outcome": "loss"}
                        ]
                    },
                    "success": "It's the same vet who tried to cure you. 'Still with us, then?' Your coat is glossy and your fleas are gone.",
                    "failure": "It's the same vet who tried to cure you. She takes your temperature in the traditional way, again, to be sure.",
                },
                {
                    "conditions": {"flags": ["was_vampire"]},
                    "success": "The vet's notes go back to when you were a vampire. 'Teeth much improved,' she says. Glossy coat, no fleas.",
                    "mild_failure": "The vet looks for your fangs, finds a great many more, and charges by the tooth.",
                    "failure": "The vet takes your temperature in the traditional way. You've been undead and this is still worse.",
                },
            ],
            "checks": {"health": 1},
            "effects": {"money": "-XS", "health": "+M", "stress": "+S"},
            "failure_effects": {"happiness": "-M", "social": "-S"},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Phone and cancel",
            "description": "You're a person. Mostly. Some days.",
            "critical_success": "The receptionist is lovely, cancels everything and sends a voucher for a free hair trim. You'll take it.",
            "success": "Cancelled. Easy. You eat a celebratory sausage.",
            "mild_success": "They cancel, but they've put you on a mailing list. You now get monthly flea leaflets.",
            "mild_failure": "They charge a cancellation fee. For a worming tablet you never wanted.",
            "failure": "They reschedule instead. For a full moon. You can't miss this one.",
            "critical_failure": "The vet turns up at your house anyway, with a net and a very large lead.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"money": "-XS", "stress": "+S"},
            "money_gained": {"critical_success": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "post_sorry_we_missed_you",
                                "option": "write_a_stiff_complaint",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You cancel in the firm voice of someone who has complained to head office. They don't argue.",
                },
            ],
        },
        {
            "label": "Tell Mum off",
            "key": "have_a_stern_word_with_mum",
            "description": "This is not acceptable, mother.",
            "critical_success": "Mum apologises, makes your favourite dinner and agrees to stop buying squeaky toys. You have a big hug.",
            "success": "Mum admits she was worried about you. You talk properly for the first time in months.",
            "mild_success": "She apologises, then asks if you'd like a walk later. You say no. You want to say yes.",
            "mild_failure": "She points out you chewed her slippers last week. It's hard to argue with that.",
            "failure": "You try to argue it out, and mum sprays you with the plant mister. It works, sadly.",
            "critical_failure": "You nod off on mum's sofa and wake up microchipped. You only find out when the scanner at the library beeps.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
        {
            "label": "Book in at the specialist monster clinic",
            "description": "A private clinic for the 'differently furred'.",
            "critical_success": "The specialist gives you a special shampoo that makes full moons painless. The best money you've ever spent.",
            "success": "The specialist is a werewolf too. You get great advice and a discount code.",
            "mild_success": "The clinic is helpful, but very expensive. The leaflets are nice, though.",
            "mild_failure": "The 'clinic' is a man in a shed with a hairdryer. He means well.",
            "failure": "The clinic is a trap run by monster collectors. You escape out of the window, poorer and very sore.",
            "critical_failure": "The collectors chase you across three fields with a net. You leave half your fur on a barbed wire fence.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-M", "health": "+L", "stress": "-M"},
            "failure_effects": {"health": -25},
        },
    ],
}
