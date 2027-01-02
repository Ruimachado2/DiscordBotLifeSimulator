# Mrs Dallow brings a whole bundle of next year's birthday cards.

EVENT = {
    "id": "cast_postie_early_birthday",
    "title": "Next Year's Birthday Cards",
    "conditions": {"cast": {"postie": "met"}},
    "description": "{postie} is waiting on the step with a bundle held together by a red rubber band. 'Your birthday cards,' she says. 'Next year's. They've come early and I've nowhere to put them.'",
    "options": [
        {
            "label": "Open the lot",
            "description": "Who has that kind of patience?",
            "critical_success": "One has money in it, and every one says something lovely. {postie} sings the song with you on the step.",
            "success": "They're warm and silly and one has money in it. {postie} enjoys watching you open them.",
            "mild_success": "Mostly they're from the dentist, but one is properly nice. {postie} is glad to be rid of them.",
            "mild_failure": "They're all from the dentist. {postie} says she did try to warn you, which she didn't.",
            "failure": "One says 'Sorry about the thing'. You pester {postie} about what thing until she goes.",
            "critical_failure": "They say things like 'Chin up' and 'Thinking of you'. You shout at {postie}, then spend a long night wondering.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"success": "+S", "critical_success": "+M"},
            "sets": {"cast": {"postie": "+1"}},
            "failure_sets": {"cast": {"postie": "-1"}},
        },
        {
            "label": "Save them for the day",
            "description": "Put them in a drawer and be strong.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_postie_warning",
                                "outcome": "win",
                                "option": "give_it_back_unopened",
                            },
                        ],
                    },
                    "success": "You put them away without peeping. 'You didn't peep last time either,' says {postie}. 'You're my favourite kind.'",
                    "failure": "The drawer rustles all night. You, who once handed back a letter unopened, give in before breakfast.",
                },
            ],
            "critical_success": "{postie} is amazed. 'Nobody ever waits,' she says, and you feel enormously calm and grown up.",
            "success": "You put them away without peeping. {postie} looks properly impressed.",
            "mild_success": "You only hold one up to the light. {postie} pretends not to see.",
            "mild_failure": "You last until she reaches the gate. She looks back at exactly the wrong moment.",
            "failure": "The drawer keeps rustling all night. You bring them back and {postie} refuses to take them.",
            "critical_failure": "The drawer jams for good with your keys inside. {postie} says it's not a postal matter.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"postie": "+1"}},
            "failure_sets": {"cast": {"postie": "-1"}},
        },
        {
            "label": "Help her finish the round",
            "conduct": "kind",
            "description": "She's looking a bit weighed down.",
            "critical_success": "You do three streets together and she shows you her secret shortcut. {postie} says you can carry her bag any time.",
            "success": "You get round in half the time and {postie} buys you a bun.",
            "mild_success": "You manage one street before your shoulder goes numb. It's appreciated.",
            "mild_failure": "You deliver a whole stack to the wrong side of the road. {postie} fetches them back in silence.",
            "failure": "A dog gets hold of the bag. {postie} does the chasing and then does the glaring.",
            "critical_failure": "You post tomorrow's letters today and half the street gets very upset early. {postie} gets the blame.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"postie": "+2"}},
            "failure_sets": {"cast": {"postie": "-1"}},
        },
        {
            "label": "Say you don't want them",
            "description": "It's bad luck, surely.",
            "critical_success": "{postie} agrees, rather relieved, and confides that she never opens hers early either. You part as friends.",
            "success": "{postie} says fair enough and finds room for them under her hat.",
            "mild_success": "{postie} sighs and keeps them. You feel free, if a little rude.",
            "mild_failure": "{postie} leaves them on the step anyway, with a look.",
            "failure": "{postie} is hurt. She carried those all the way from next year.",
            "critical_failure": "{postie} drops the bundle in a puddle and walks off. You're left fishing out soggy cards.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "failure_sets": {"cast": {"postie": "-2"}},
        },
        {
            "label": "Give her a lift round",
            "conduct": "kind",
            "description": "The car's right there.",
            "conditions": {
                "flags": [
                    "item_car",
                ],
                "experiences": [
                    "driving",
                ],
            },
            "critical_success": "You finish a week's round in an hour, including next week's. {postie} is so happy she sorts you a card with money in.",
            "success": "Windows down, post flying out of your hands into letterboxes. She has never been home so early.",
            "mild_success": "You do most of it. She makes you stop at every gate.",
            "mild_failure": "You keep overshooting and reversing.",
            "failure": "The wind takes a tray of next spring's post out of the window.",
            "critical_failure": "You drive into next Tuesday, scrape the car on it and pay to have it seen to.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": -180,
            },
            "sets": {
                "cast": {
                    "postie": "+2",
                },
            },
            "failure_sets": {
                "cast": {
                    "postie": "-1",
                },
            },
        },
    ],
}
