# The Chair Next Door

EVENT = {
    "id": "hair_neighbour_chair",
    "faction": "neighbours",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "cast": {
            "neighbour": "met",
        }
    },
    "title": "The Chair Next Door",
    "description": "Halfway through your hair wash, you realise {neighbour} is in the next chair, with foil in their hair and looking straight at you. There is no escape for forty minutes.",
    "options": [
        {
            "label": "Make small talk",
            "description": "Start with the weather.",
            "critical_success": "You cover weather, hedges and the meaning of life. {neighbour} says it was the best afternoon in years.",
            "success": "A perfectly pleasant chat about bin day. You get on better now.",
            "mild_success": "You manage hedges, then run out of things to say and both stare at a shampoo poster.",
            "mild_failure": "You ask how the roses are. The roses died. It was in the newsletter.",
            "failure": "You compliment the foils in a way that sounds like sarcasm.",
            "critical_failure": "With water in your ears you agree loudly to something. You're now on a committee.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {
                "cast": {"neighbour": "+1"},
                "rep": {"neighbours": "+1"},
            },
            "failure_sets": {
                "cast": {
                    "neighbour": "-1",
                }
            },
        },
        {
            "label": "Hide in a magazine",
            "description": "An old one about caravans.",
            "critical_success": "The caravan article is superb, and {neighbour} respects a serious reader.",
            "success": "You stay hidden until the foils come off and they leave.",
            "mild_success": "You stay hidden, though the magazine is upside down.",
            "mild_failure": "{neighbour} reads it over your shoulder, aloud.",
            "failure": "The magazine goes in the sink, along with your dignity.",
            "critical_failure": "You tear out a page without thinking. It was a page the whole salon was saving.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Trade gossip",
            "description": "Offer something exciting.",
            "critical_success": "You swap secrets so good that the hairdresser stops cutting to take notes.",
            "success": "Everyone loves your story about the missing gnome.",
            "mild_success": "They knew yours already, but appreciated the effort.",
            "mild_failure": "Your gossip turns out to be about their cousin.",
            "failure": "Your gossip turns out to be about them.",
            "critical_failure": "The hairdryer stops just as you shout the worst part to the entire salon.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+L"},
            "difficulty": "hard",
            "failure_effects": {"social": "-M"},
            "sets": {
                "cast": {
                    "neighbour": "+1",
                }
            },
            "failure_sets": {
                "cast": {"neighbour": "-1"},
                "rep": {"neighbours": "-1"},
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "hair_saturday_job",
                                "option": "listen_to_the_gossip",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You learned your trade leaning on a salon broom. {neighbour} is spellbound.",
                    "failure": "Your best stories come from your Saturday job, and half of them are about their family.",
                },
            ],
            "critical_failure_effects": {"social": -40},
        },
    ],
}
