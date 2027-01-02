EVENT = {
    "id": "lintwold_mothball_bandits",
    "title": "The Mothball Bandits",
    "place": "lintwold",
    "description": (
        "A smell like your grandmother's cupboard hits you just before the "
        "ambush. Round white shapes roll out from behind the lint dunes: "
        "the Mothball Bandits, the most feared outlaws in Lintwold. "
        "'Your pockets,' growls the biggest. 'Empty them.'"
    ),
    "options": [
        {
            "label": "Fight them off",
            "description": "They're mothballs. How tough can they be?",
            "critical_success": "You roll the leader into the others like a bowling ball. The whole gang rolls away down a hill, and the moths cheer you as a hero.",
            "success": "You kick the leader into a lint drift and the rest scatter. Turns out mothballs are all smell and no punch.",
            "mild_success": "You fend them off, though you'll smell of mothballs for a week. Everyone will think you're very old.",
            "mild_failure": "There are more of them than you thought. You escape, but the fumes leave you dizzy and weepy.",
            "failure": "They surround you and roll over you, one by one. You're bruised all over and smell of wardrobes.",
            "critical_failure": "The gang knocks you flat and sits on you until you pass out from the fumes. You wake up hours later, very confused.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": -20},
            "deadly": "Rolled flat by the Mothball Bandits in Lintwold. Smelled of wardrobes for ever after.",
        },
        {
            "label": "Hand over your pocket fluff",
            "description": "In Lintwold, pocket fluff is worth a fortune.",
            "critical_success": "Your fluff is the very best tumble-dryer kind. The bandits are so impressed they give you some of what they've stolen and a mothball medal.",
            "success": "The bandits sniff your fluff, nod approvingly and let you go. One even tips his hat. Bandits have manners here.",
            "mild_success": "They take the fluff and a button, but leave you alone. Fair, by bandit standards.",
            "mild_failure": "Your fluff is low quality. They take it anyway, plus your shoelaces, just to be nasty.",
            "failure": "The bandits take your fluff, your coins and your dignity. You walk away with your trousers held up by hand.",
            "critical_failure": "They're insulted by your fluff and roll you down a hill. At the bottom, a second gang is waiting.",
            "checks": {"social": 1},
            "effects": {"money": "-XS", "stress": "-S"},
            "failure_effects": {"stress": "+M", "money": "-XS"},
            "money_gained": {"critical_success": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "lintwold_button_market",
                                "option": "pinch_a_shiny_button",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "'We heard about the button,' says the biggest, with real respect. 'You're a thief like us!' They tip their hats and let you go.",
                    "failure": "'You're the button thief,' they say. They take your fluff, your coins and your dignity, to pay back the market.",
                }
            ],
        },
        {
            "label": "Run for it",
            "description": "Mothballs roll. You can run. Probably faster.",
            "critical_success": "You sprint so fast you leave a lint trail. The bandits give up, and you find a lovely hidden valley while you're at it.",
            "success": "You outrun them easily. Mothballs are very bad at going uphill.",
            "mild_success": "You get away, puffing. One bandit follows you for a while, then gets stuck in a sock.",
            "mild_failure": "You run straight into a lint bog and have to wade out while they laugh. They lose interest.",
            "failure": "You run downhill. Mothballs are very good at going downhill. You're caught and pelted.",
            "critical_failure": "You run, trip and roll down a slope faster than the bandits. You crash into a coat-hanger tree at the bottom.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
    ],
}
