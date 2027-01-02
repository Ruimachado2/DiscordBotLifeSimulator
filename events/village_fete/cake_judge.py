# Emergency Cake Judge

EVENT = {
    "id": "fete_cake_judge",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Emergency Cake Judge",
    "description": "The cake judge has been taken ill after one scone too many. Twelve bakers are looking round the tent for a replacement, and they have all noticed you.",
    "options": [
        {
            "label": "Judge fairly and fearlessly",
            "conduct": "honest",
            "description": "Taste everything. Tell the truth.",
            "critical_success": "Your verdicts are so wise that a losing baker thanks you. It's never happened before.",
            "success": "You give the rosette to the best cake and, astonishingly, everyone agrees.",
            "mild_success": "You pick a good cake. Two bakers will now only give you a cold little nod.",
            "mild_failure": "Seven cakes in, you can't tell lemon from coffee, and it shows.",
            "failure": "You award first place to a shop-bought one with the price still underneath.",
            "critical_failure": "You call a cake dry in front of the woman who has won since 1979. The whole tent turns against you.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": 20},
            "checks": {"intelligence": 1, "social": 1},
            "difficulty": "hard",
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_sets": {"rep": {"neighbours": "-1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_sponge_challenger",
                                "option": "accept_the_bake_off",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "success": "The woman in the cardigan is one of the twelve. You give the rosette to the best cake, hers or not, and even she nods.",
                    "mild_failure": "The woman in the cardigan is one of the twelve, and watching you struggle with lemon and coffee is plainly the best day of her year.",
                    "failure": "You award first place to a shop-bought one. The woman in the cardigan photographs you doing it.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_sponge_entry",
                                "option": "bake_it_from_scratch",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The bakers remember your rosette in the sponge class, so they take your word for it. Everyone agrees.",
                    "failure": "You award first place to a shop-bought one. 'And you with a rosette,' says somebody, very quietly.",
                },
            ],
        },
        {
            "label": "Give everybody a rosette",
            "description": "Nobody loses on your watch.",
            "critical_success": "Twelve bakers weep with joy and each insists you take their cake home. You have twelve cakes.",
            "success": "Smiles all round. One of them wraps you up a slab of fruit cake.",
            "mild_success": "Most are pleased. One says a prize for everyone is a prize for no one.",
            "mild_failure": "You run out of rosettes at nine and have to draw the rest on napkins.",
            "failure": "The bakers are insulted. They wanted blood.",
            "critical_failure": "The committee cancels the whole competition and bans you from the tent with a little sign.",
            "effects": {"happiness": "+S"},
            "checks": {"social": 1},
            "critical_failure_effects": {"social": -35},
        },
        {
            "label": "Eat until you're sure",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_first_meeting",
                                "option": "just_eat_the_biscuits",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Committee biscuits were excellent training. Thorough, sticky and very happy work, and your verdict is warmly received.",
                    "mild_success": "Even with all that committee biscuit training, you can only announce a winner while lying down.",
                },
            ],
            "description": "This is a serious matter. It needs second helpings.",
            "critical_success": "You finish all twelve cakes and remain upright. The bakers have never felt so appreciated.",
            "success": "Thorough, sticky and very happy work. Your verdict is warmly received.",
            "mild_success": "You get a winner out eventually, from a lying-down position.",
            "mild_failure": "You judge eleven and can't face the twelfth, who takes it personally.",
            "failure": "You're sick behind the marquee, and the bakers guess what that means about their cakes.",
            "critical_failure": "You are wheeled out on the jam trolley, still murmuring about buttercream.",
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": -20},
            "checks": {"fitness": 1},
        },
        {
            "label": "Judge with the authority of the sash",
            "description": "Nobody argues with a Chief.",
            "critical_success": "Your verdict's so fair that all twelve bake you one to say thank you.",
            "success": "Twelve bakers nod gravely. You're sent home with slices.",
            "mild_success": "A ruling is made and, to general surprise, obeyed.",
            "mild_failure": "They accept your ruling and stop saving you a seat.",
            "failure": "You give first prize to a cake that was only there as a doorstop.",
            "critical_failure": "Somebody argues with a Chief. Then twelve somebodies, with icing.",
            "key": "member_chiefs_verdict",
            "conditions": {
                "flags": [
                    "member_neighbours",
                ],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
