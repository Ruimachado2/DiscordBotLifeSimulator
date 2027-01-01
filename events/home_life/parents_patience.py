# The Eviction of Love
# Adults still living at home will eventually be pushed out.

EVENT = {
    "id": "home_parents_patience",
    "stages": ["young_adult", "adult"],
    "conditions": {"living": "parents"},
    "weight": 3,
    "title": "The Eviction of Love",
    "description": (
        "Your parents have hired a mariachi band to follow you around "
        'the house singing "Time to Go". Your mum has started '
        'introducing you to guests as "our lodger".\n\n'
        "This is no longer a hint."
    ),
    "options": [
        {
            "label": "Finally move out",
            "description": "Find a flatshare. It's time.",
            "critical_success": "The mariachi band plays you all the way to your new flatshare. Your flatmates are delightful, and your parents send a cake every Sunday.",
            "success": "The band plays you out of the front door. Your parents cry with joy. Your new flatmates seem normal-ish.",
            "mild_success": "You move out, but the mariachi band moves in next door. They play your theme tune every time you leave the house.",
            "mild_failure": "You move into a flatshare, but the only room left is the cupboard under the stairs. It's cosy. It's also where the boiler lives.",
            "failure": "You move into the only room you can afford: a converted lift that still goes up and down.",
            "critical_failure": "You move into a flatshare with six strangers, a parrot and a broken lift. Your parents have already turned your room into a mariachi rehearsal space.",
            "checks": {"social": 1, "money": 1},
            "effects": {"happiness": "+M", "social": "+M", "money": "-M"},
            "sets": {"living": "shared"},
            "failure_sets": {"living": "shared"},
        },
        {
            "label": "Start paying them rent",
            "description": "Money talks. Mariachi walks.",
            "critical_success": "Your parents accept the rent, fire the band and frame your first payment. Your mum now calls you 'our favourite lodger' and means it kindly.",
            "success": "Your parents accept. The band is dismissed, and your mum stops calling you the lodger. Mostly.",
            "mild_success": "Your parents accept the money, but the band stays on part-time. They now only sing at breakfast.",
            "mild_failure": "Your parents take the rent, then add a charge for use of the sofa. You sit on the floor out of principle.",
            "failure": "Your parents take the money, then put the rent up. Then they charge for Wi-Fi.",
            "critical_failure": "Your parents take the rent, raise it, charge for hot water and rehire the band with your money. The new song is called 'Time to Pay'.",
            "checks": {"money": 1},
            "effects": {"money": "-L", "stress": "-M", "happiness": "+XS"},
        },
        {
            "label": "Out-sing the mariachi band",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "neighbour_opera_wall",
                                "option": "sing_back",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "Those nights of opera through the wall pay off. The band joins your side and your parents give up.",
                    "critical_success": "You hit the high note from the sausage song. The band weeps, signs you up and your parents let you stay for ever.",
                },
            ],
            "description": "Fight music with music.",
            "critical_success": "Your counter-serenade is so stunning that the band begs to be your backing group. Your parents give up and you all tour the living room.",
            "success": "Your counter-serenade is so beautiful the band joins your side. Your parents give up and join in.",
            "mild_success": "You win the sing-off but lose your voice. Your parents let you stay, as long as you communicate entirely by maracas.",
            "mild_failure": "You lose the sing-off by one note. The band is very nice about it and carries your boxes to a flatshare, playing all the way.",
            "failure": "You lose the sing-off badly. The band writes a new song about it. It's a hit.",
            "critical_failure": "You hit a note so wrong that the band quits music, your parents pack your bags in silence and the neighbours applaud as you leave for a flatshare.",
            "critical_failure_effects": {"social": -25},
            "checks": {"happiness": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"happiness": "-M", "social": "-M"},
            "failure_sets": {"living": "shared"},
        },
        {
            "label": "Pretend you've already left",
            "description": "Live in the loft. Very quietly.",
            "critical_success": "You live in the loft so quietly that your parents let out your old room. The lodger thinks the house is haunted and slips you money to stop.",
            "success": "Nobody suspects a thing. You live like a ghost, eating leftovers at 3 a.m.",
            "mild_success": "Loft life works, but you have to come down for the bathroom. Your mum has spotted you twice, decided you're a ghost and started leaving offerings.",
            "mild_failure": "Your mum hears you sneeze in the loft. Nobody shouts. Your parents just help you pack and drop you at a flatshare with a sandwich.",
            "failure": "Your dad finds you in the loft with a camping stove. He doesn't even say anything. He just points.",
            "critical_failure": "The camping stove sets off the smoke alarm. The fire brigade carry you out of the loft, your parents applaud, and your stuff is in a flatshare by teatime.",
            "checks": {"stress": -1, "intelligence": 1},
            "effects": {"stress": "-S", "money": "+XS"},
            "failure_effects": {"happiness": "-M", "social": "-S"},
            "failure_sets": {"living": "shared"},
        },
    ],
}
