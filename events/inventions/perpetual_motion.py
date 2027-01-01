# The Perpetual Motion Machine

EVENT = {
    "id": "invent_perpetual_motion",
    "weight": 0.5,
    "title": "The Perpetual Motion Machine",
    "description": (
        "After a long night in the shed with a bicycle wheel, three magnets "
        "and a hamster wheel (hamster not included), you've built it: a "
        "machine that never stops.\n\n"
        "Scientists say this is impossible. The machine disagrees. It is "
        "spinning faster than when you started."
    ),
    "options": [
        {
            "label": "Switch it on properly",
            "description": "Full power. What could go wrong?",
            "critical_success": (
                "The machine hums, then powers your house, your street and "
                "half the town. The energy company buys the design for a "
                "fortune so large they pay you in instalments by lorry."
            ),
            "success": (
                "It runs all night and charges every phone you own. You "
                "feel like a genius and the kettle boils for free."
            ),
            "mild_success": (
                "It runs for an hour, then just for the lamp. Half a miracle, but a bright one."
            ),
            "mild_failure": (
                "It spins backwards and unwinds every clock in the house. "
                "Everyone is late for a day."
            ),
            "failure": (
                "It sparks, smokes and spins off into the hedge. The "
                "neighbours file a complaint and you lose some sleep."
            ),
            "critical_failure": (
                "The machine needs fuel. It finds your bank card. By morning "
                "it has eaten your entire savings, every last coin, and is "
                "spinning happily on top of the empty piggy bank."
            ),
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 20},
            "standing": {"failure": {"neighbours": "-1"}},
            "critical_success_effects": {"money": 4000},
            "critical_failure_effects": {"money": "=0"},
        },
        {
            "label": "Patent it first",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_sock_matcher",
                                "option": "patent_it",
                            },
                        ],
                    },
                    "success": "The same patent clerk says 'Still good socks?' and waves it through.",
                    "failure": "The patent clerk recognises you. 'No,' he writes, 'and how are the socks?'",
                },
            ],
            "description": "Paperwork before glory.",
            "critical_success": (
                "The patent office approves it in record time, and a tech "
                "giant immediately buys the patent for a huge pile of money. "
                "You frame the cheque next to the hamster wheel."
            ),
            "success": (
                "The patent goes through. Engineers ring you for advice and "
                "you feel very important and quite clever."
            ),
            "mild_success": (
                "The patent is approved, but only for 'decorative spinning object'. Half the glory."
            ),
            "mild_failure": (
                "The patent office asks for the form in triplicate, then in "
                "quadruplicate. You lose the fee and an afternoon."
            ),
            "failure": (
                "The patent is rejected because 'that is impossible'. You "
                "send a video. They reject the video."
            ),
            "critical_failure": (
                "You're trapped in an endless loop of patent forms, each "
                "one requiring the previous one. It is, ironically, "
                "perpetual. Your stress hits the ceiling and stays there."
            ),
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "intelligence": "+S", "social": "+S"},
            "critical_success_effects": {"money": 2500},
            "critical_failure_effects": {"stress": "=100", "happiness": -20},
        },
        {
            "label": "Show it to {friend}",
            "description": "Every genius needs a witness.",
            "conditions": {"flags": ["best_friend"]},
            "critical_success": (
                "{friend} films it, posts it and it goes everywhere. "
                "Scientists, celebrities and a confused king all want to "
                "meet you. You're the talk of the town."
            ),
            "success": (
                "{friend} is amazed and tells everyone. You're invited to "
                "three dinners to explain it, badly."
            ),
            "mild_success": (
                "{friend} is impressed but thinks it's a fidget spinner. Half the awe."
            ),
            "mild_failure": (
                "The machine stops the moment {friend} looks at it, then "
                "starts again as they leave. Nobody believes you."
            ),
            "failure": (
                "{friend} pokes it. It whacks them on the nose. They "
                "tell the group chat you built a nose-punching machine."
            ),
            "critical_failure": (
                "The machine spins so fast it rolls out of the shed with "
                "{friend}'s coat tangled in it. The whole street watches "
                "you chase it into the river."
            ),
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "critical_success_effects": {"social": 25},
            "critical_failure_effects": {"social": -25},
        },
        {
            "label": "Smash it with a hammer",
            "description": "Some things humans aren't meant to know.",
            "critical_success": (
                "One clean swing and the machine stops. The silence is "
                "beautiful. A deep, total calm comes over you, as if the "
                "universe has said thank you."
            ),
            "success": (
                "You smash it and feel wonderfully relieved. The laws of physics breathe a sigh."
            ),
            "mild_success": ("It takes eleven swings, but it stops. Half the relief, a sore arm."),
            "mild_failure": (
                "Every piece keeps spinning on its own. You now have twelve smaller machines."
            ),
            "failure": (
                "The hammer bounces off and hits the shed. The shed falls "
                "down. The machine keeps going."
            ),
            "critical_failure": (
                "The pieces reassemble overnight, slightly bigger, and "
                "leave a note: 'rude'. You can hear it spinning through the "
                "wall when you try to sleep."
            ),
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "critical_success_effects": {"stress": "=0"},
            "critical_failure_effects": {"happiness": -20},
            "money_lost": {"failure": "-M"},
        },
    ],
}
