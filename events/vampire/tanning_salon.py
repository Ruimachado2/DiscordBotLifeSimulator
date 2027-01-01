# The Tanning Salon
# A friend thinks you look 'a bit peaky'. She's booked you a session.

EVENT = {
    "id": "vamp_tanning_salon",
    "forms": ["vampire"],
    "weight_grows": 0.3,
    "no_tokens": True,
    "title": "The Tanning Salon",
    "description": (
        "Your friend Tracey thinks you look 'a bit peaky'. She's booked "
        "you twenty minutes on the sunbed at Glow For It, as a birthday "
        "present. She's very proud of herself.\n\n"
        "The sunbed hums. It is very bright. Tracey is waving from "
        "reception."
    ),
    "options": [
        {
            "label": "Lie on the sunbed, just briefly",
            "description": "It's only a bit of light. How bad can it be?",
            "critical_success": "The bulbs blow the second you lie down. You get a free voucher and a lovely nap in the dark.",
            "success": "You set the timer for two seconds. You come out slightly crispy, but Tracey says you're 'glowing'.",
            "mild_success": "You lie down for five seconds and smoke a bit. Tracey thinks you've just got a cold.",
            "mild_failure": "Ten seconds in, your eyebrows catch fire. You put them out with a smoothie.",
            "failure": "You come out smoking like a bonfire. The fire alarm goes off and the salon is evacuated.",
            "critical_failure": "You climb out as a small, warm pile of glittery ash with your shoes on top. You rebuild yourself, slowly, in a cupboard.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"social": "+M", "health": "-S"},
            "failure_effects": {"health": -30},
            "deadly": "Booked twenty minutes on a sunbed. Tanned to a fine, even ash",
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Swap the bulbs for party lights",
            "description": "Sneak into the back. Fiddle with the fuses.",
            "critical_success": "You turn the salon into a disco. Tracey loves it, the staff love it and the salon becomes a nightclub.",
            "success": "You lie under twinkly fairy lights for twenty minutes. Tracey thinks you look amazing.",
            "mild_success": "The bulbs work, but they're green. You come out a pleasant shade of lime.",
            "mild_failure": "You blow the fuse for the whole street. Tracey has to finish her nails in the dark.",
            "failure": "The manager catches you up a ladder holding a fistful of bulbs. You're banned from Glow For It until Tracey talks them round.",
            "critical_failure": "You fit one real sun bulb by mistake. It finds you. It finds your hair. You run home bald and smoking.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-M", "social": "-M"},
        },
        {
            "label": "Tell Tracey the truth",
            "conduct": "honest",
            "description": "You're a vampire. Sunbeds are a no.",
            "critical_success": "Tracey thinks it's the coolest thing she's ever heard and starts bringing you blood oranges. Best friends forever.",
            "success": "Tracey takes it surprisingly well. She swaps your sunbed for a nice massage.",
            "mild_success": "Tracey believes you, but now she keeps asking you to turn into a bat at parties.",
            "mild_failure": "Tracey thinks you're joking and books you a double session.",
            "failure": "Tracey thinks you're mocking her present and storms off. She un-follows you everywhere.",
            "critical_failure": "Tracey believes you and tells the whole salon, who tell the local paper. There are hunters in the car park.",
            "critical_success_sets": {"flags": ["best_friend"], "friend_name": "Tracey"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "Tracey thinks it's the coolest thing she's ever heard and starts bringing you blood oranges. She says you're her favourite mortal.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"social": "-M", "stress": "+M"},
        },
        {
            "label": "Fake an emergency and flee",
            "description": "'Oh no, I left the coffin on!'",
            "critical_success": "You flee so dramatically that Tracey thinks you're a secret agent. She never mentions the sunbed again.",
            "success": "You get away. Tracey keeps the voucher for herself and is very happy.",
            "mild_success": "You escape, but Tracey makes you promise to come next week.",
            "mild_failure": "You run out of the wrong door and straight into the fake-tan booth. You're orange for a week.",
            "failure": "You flee into the midday sun outside. You have to hide under a parked car until dusk.",
            "critical_failure": "You run out into broad daylight and smoulder all the way home, stopping at every bus shelter.",
            "critical_failure_effects": {"health": -35},
            "checks": {"health": 1, "intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-L"},
        },
    ],
}
