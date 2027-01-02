# {neighbour} Has the Microphone

EVENT = {
    "id": "fete_neighbour_tannoy",
    "faction": "neighbours",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "conditions": {"cast": {"neighbour": "met"}},
    "title": "{neighbour} Has the Microphone",
    "description": "{neighbour} has got hold of the fête loudspeaker and is announcing things that aren't on the programme. He has just started talking about your hedge.",
    "options": [
        {
            "label": "Wrestle back the microphone",
            "description": "Before he starts on the bins.",
            "critical_success": "You take over and are so good that you're booked for every fête until the end of time, with a fee.",
            "success": "You get the microphone and announce the raffle. Order is restored.",
            "mild_success": "You get it, along with several seconds of feedback.",
            "mild_failure": "He won't let go, and everyone hears the two of you fighting over it.",
            "failure": "You pull the wrong lead and silence the brass band instead.",
            "critical_failure": "Everyone for miles hears what you mutter to yourself.",
            "effects": {"social": "+M"},
            "checks": {"fitness": 1, "social": 1},
            "money_gained": {"critical_success": "+S"},
            "sets": {"cast": {"neighbour": "-1"}},
            "failure_sets": {"cast": {"neighbour": "-1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "neighbour_hedge_war", "option": "lean_into_it"}]
                    },
                    "mild_failure": "He keeps hold, and the whole field hears about the hedge Clive cut into the shape of you, nose and all.",
                    "failure": "You pull the wrong lead and silence the brass band, just in time for everyone to hear 'and Clive got the nose just right!'.",
                }
            ],
        },
        {
            "label": "Praise his marrows loudly",
            "description": "Distract him with kindness.",
            "critical_success": "He's so moved he announces you as the finest neighbour in the county, and means it.",
            "success": "He beams and moves on to a long, harmless speech about compost.",
            "mild_success": "He accepts the compliment but still mentions the hedge once.",
            "mild_failure": "He hasn't got marrows. He explains this to the whole field.",
            "failure": "He thinks you're being sarcastic, over the speakers.",
            "critical_failure": "He starts a list of everything you've ever borrowed. It is long and in ABC order.",
            "effects": {"social": "+S", "stress": "-S"},
            "checks": {"social": 1},
            "sets": {"cast": {"neighbour": "+1"}},
            "failure_sets": {"cast": {"neighbour": "-1"}},
        },
        {
            "label": "Hide in the cake tent",
            "description": "What you can't hear can't hurt.",
            "critical_success": "A baker takes pity and hides you behind the sponges with a plate. Best fête ever.",
            "success": "Muffled by canvas and buttercream, you have a lovely time.",
            "mild_success": "You hear your name once, but you've got cake, so you don't care.",
            "mild_failure": "The speaker is inside the cake tent.",
            "failure": "He announces that you're hiding in the cake tent.",
            "critical_failure": "He leads the whole fête in after you, still talking.",
            "effects": {"happiness": "+S"},
            "checks": {"happiness": 1},
            "difficulty": "easy",
        },
        {
            "label": "Sell the crowd sponges to throw",
            "description": "You know how to run a stall.",
            "conditions": {
                "happened": [
                    {
                        "event": "fete_sponge_stocks",
                        "option": "sell_the_sponges_instead",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "You sell out in a minute. {neighbour} leaves the field to applause, dripping, and you keep a good share of the money.",
            "success": "A well-thrown sponge ends the broadcast.",
            "mild_success": "One sponge hits him. He carries on, a bit wet.",
            "mild_failure": "They miss him and hit the raffle.",
            "failure": "They throw them at you.",
            "critical_failure": "{neighbour} announces your prices, and your hedge, together.",
            "effects": {"money": "+S", "happiness": "+S"},
            "checks": {"intelligence": 1},
            "sets": {"cast": {"neighbour": "-1"}},
            "failure_sets": {"cast": {"neighbour": "-1"}},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
