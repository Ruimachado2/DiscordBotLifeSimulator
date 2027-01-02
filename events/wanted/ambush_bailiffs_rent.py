# The bailiffs call about the rent (data/wanted.py). Drawn only after an
# debts or an eviction notice were ignored; the mural ambush covers the other way in.

EVENT = {
    "id": "ambush_bailiffs_rent",
    "title": "Unpaid Bills at Dawn",
    "description": (
        "AMBUSH. 6:04 in the morning. Two bailiffs in hi-vis jackets stand on your "
        "doorstep with a clipboard. One of them is holding the pile of letters you "
        "hid under the fruit bowl. Another is quietly measuring the telly.\n\n"
        "'We did write,' says the tallest one, kindly."
    ),
    "ambush": "bailiffs",
    "no_tokens": True,
    "conditions": {
        "not_happened": [
            {
                "event": "wanted_rude_mural",
                "option": "paint_a_rude_mural_of_the_mayor",
                "outcome": "win",
            }
        ]
    },
    "options": [
        {
            "label": "Pay what you can",
            "description": "It's a lot. It has a payment plan and a serious little graph.",
            "critical_success": "You pay, and they admit they've seen far worse. They tear up the late fee and shake your hand. The case is closed.",
            "success": "You pay what you owe and sign nine forms. The case is closed.",
            "mild_success": "You pay most of it, and they take the telly as a deposit. The case is closed.",
            "mild_failure": "You pay, but there's a 'doorstep visit fee' on top. At least the case is closed.",
            "failure": "You pay what you owe, the fee and the price of the clipboard. The case is closed.",
            "critical_failure": "You pay, and they take the sofa 'for the paperwork'. The case is closed. So is your living room.",
            "difficulty": "easy",
            "checks": {"intelligence": 1},
            "effects": {"money": "-L", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["-wanted_bailiffs"]},
            "failure_sets": {"flags": ["-wanted_bailiffs"]},
        },
        {
            "label": "Say you were promised more time",
            "key": "say_the_landlord_promised_more_time",
            "description": "Somebody did, in a way. In your heart.",
            "critical_success": "The bailiffs ring their office, where a man panics and agrees to anything. The case is closed for good.",
            "text_variants": [
                {
                    "conditions": {"flags": ["heist_has_marrow"]},
                    "success": "You say it with a warm golden marrow under your jumper and the confidence of someone with bigger problems. They close the case.",
                    "failure": "The landlord has never heard of you. Also, the tallest one wants to know what that is under your jumper. They fine you and leave before you can explain.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "post_sorry_we_missed_you",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You explain that the post is useless, with the conviction of someone who knows that red card. They give up.",
                    "failure": "You blame the post. The tallest one points at the pile from under your own fruit bowl.",
                },
            ],
            "success": "You sound so sure that they give up and close the case.",
            "mild_success": "They don't believe you, but the paperwork would take all week. The case is closed.",
            "mild_failure": "They write down everything you say. The file gets thicker.",
            "failure": "Their office, when rung, has never heard of any such promise. They fine you for wasting their time.",
            "critical_failure": "Their manager arrives on the doorstep, furious, with a second clipboard.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"money": "-M", "stress": "+M"},
            "sets": {"flags": ["-wanted_bailiffs"]},
        },
        {
            "label": "Hide in the airing cupboard",
            "description": "They can't take away what they can't see.",
            "critical_success": "They search every room except one. They leave, confused. They'll be back.",
            "success": "You hold your breath among the towels for twenty minutes. They go. They'll be back.",
            "mild_success": "One of them sees your sock, but it's nearly lunch. They go. They'll be back.",
            "mild_failure": "They take the telly while you hide. You hear it go.",
            "failure": "You sneeze. They fine you for the unpaid bills and for 'hiding from officials'.",
            "critical_failure": "The door sticks. The fire brigade is called. The fire brigade also fines you.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"money": "-M", "stress": "+S"},
        },
        {
            "label": "Let Pib get the door",
            "description": "He's been really wanting visitors.",
            "critical_failure": "Pib tells the tallest bailiff where you keep everything, then offers to hold the clipboard while they look.",
            "failure": "Pib invites the tallest bailiff in for tea and shows them your bedroom. They'll be back, and they know the way.",
            "mild_failure": "Pib puts the kettle on. The tallest bailiff stays for three hours and leaves a note of what's still owing.",
            "mild_success": "Pib talks so long about his mum that the tallest bailiff gives up, just to get away. You're no longer wanted.",
            "success": "Pib serves tea so dreadful that the tallest bailiff signs anything to be excused from a second cup. You're no longer wanted.",
            "critical_success": "Pib and the tallest bailiff get on very well and swap addresses. It was all a misunderstanding, apparently. You're no longer wanted.",
            "conditions": {
                "flags": ["demon_haunting"],
            },
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": ["-wanted_bailiffs"],
            },
        },
        {
            "label": "Make a getaway in the car",
            "description": "Keys, coat, go. It won't stop them for long.",
            "critical_failure": "You reverse into the bailiffs and then into your own gatepost.",
            "failure": "It won't start. The bailiffs helpfully wait, then surround you.",
            "mild_failure": "You get to the end of the road and meet the bailiffs coming the other way.",
            "mild_success": "You get away, the long way round, with the handbrake on.",
            "success": "You drive off round the corner while the bailiffs are still looking for their glasses.",
            "critical_success": "A getaway so smooth that you stop for chips on the way. You've never felt so alive.",
            "conditions": {
                "flags": ["item_car"],
                "experiences": ["driving"],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "health": -15,
                "stress": "+M",
            },
        },
    ],
}
