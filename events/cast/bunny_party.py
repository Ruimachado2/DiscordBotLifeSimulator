# The bunny-suit man gatecrashes. The hard option sends him away for
# good, which also ends his taunts.

EVENT = {
    "id": "cast_bunny_party",
    "title": "An Uninvited Guest",
    "description": (
        "You're having a few people round. The crisps are out, the music is fine, and "
        "then the doorbell goes. It's {bunny}, in the bunny suit, holding a trifle.\n\n"
        "'You forgot to invite me,' he says. 'I forgave you.' He walks in. None of your "
        "guests say anything. Not one of them looks at him."
    ),
    "conditions": {"cast": {"bunny": "met"}},
    "stages": ["young_adult", "adult", "senior"],
    "options": [
        {
            "label": "Let him join in",
            "text_variants": [
                {
                    "conditions": {
                        "cast": {
                            "bunny": "met",
                        },
                        "happened": [
                            {
                                "event": "cast_bunny_queue",
                            }
                        ],
                    },
                    "success": "{bunny} has brought carrot sticks, from his forty bags. He laughs at all your jokes. It's nice to have a fan, even a strange one.",
                    "failure": "{bunny} tells every guest about the day in the supermarket queue. Somehow they all laugh at you.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_cook_arrives",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "{bunny} takes a plate. Somewhere he has got hold of your usual, and he offers you the first bite. It's nice, and strange.",
                },
            ],
            "description": "It's a party. Live a little.",
            "critical_success": "{bunny} turns out to be a brilliant dancer. Everyone has the best night, even if nobody can remember who the rabbit was.",
            "success": "{bunny} hovers by the crisps, laughing at all your jokes. It's nice to have a fan, even a strange one.",
            "mild_success": "{bunny} mostly behaves. He only tells one guest about your failures, and they were too drunk to follow.",
            "mild_failure": "{bunny} spends the evening in the corner, staring at you. People ask why you keep looking at the corner.",
            "failure": "{bunny} tells every guest the story of your worst day ever, in detail. Somehow they all leave early.",
            "critical_failure": "{bunny} eats the entire trifle, bowl and all. Your friends watch you clean up a trifle that, to them, was never there.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "happiness": "-S"},
            "sets": {"cast": {"bunny": "+2"}},
            "failure_sets": {"cast": {"bunny": "+1"}},
        },
        {
            "label": "Ask a guest if they can see him",
            "description": "Settle it once and for all.",
            "critical_success": "Your friend looks right at {bunny} and says 'mate, love the ears'. Then they ask who you're talking to. You give up asking.",
            "success": "'The rabbit? Course I can,' says your friend. Later, you realise they were looking at the poster on the wall.",
            "mild_success": "Your friend says 'sort of?' and squints. {bunny} poses for them. Nobody is any the wiser.",
            "mild_failure": "Your friend says 'see who?' {bunny} mouths the same words at the same time.",
            "failure": "Your friend sees nothing, and spends the rest of the party asking if you're all right. You are not all right.",
            "critical_failure": "You ask everyone, one by one. Nobody sees him. {bunny} gets a round of applause from no one.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "sets": {"cast": {"bunny": "-1"}},
            "failure_sets": {"cast": {"bunny": "+0"}},
        },
        {
            "label": "Hide in the kitchen",
            "description": "He can have the living room.",
            "critical_success": "You and your two good friends end up in the kitchen having the best chat of the year. The bunny never comes in.",
            "success": "The kitchen is where the real party is anyway. You forget all about {bunny} until you find the trifle bowl, licked clean.",
            "mild_success": "You hide in the kitchen. So does {bunny}. But he stays quiet and does the washing up.",
            "mild_failure": "You hide in the kitchen all night. Your guests think you've gone off them.",
            "failure": "{bunny} follows you into the kitchen and stands in the fridge light. Nobody gets another drink.",
            "critical_failure": "You hide in the kitchen so long the party ends. {bunny} lets everyone out and locks the door behind them. From the inside.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"social": "-S"},
            "sets": {"cast": {"bunny": "-1"}},
            "failure_sets": {"cast": {"bunny": "-1"}},
        },
        {
            "label": "Tell him to leave and never come back",
            "description": "Look him in the eye holes. Mean it.",
            "difficulty": "hard",
            "critical_success": "'Fine,' says {bunny}. He puts the trifle down, takes a long last look at you and hops out into the night. You never see him again.",
            "success": "{bunny} holds your stare, then sags. 'Nobody's ever said it like they meant it,' he says, and leaves for good. The room gets brighter.",
            "mild_success": "{bunny} argues, sulks and finally goes, slamming the door. In the morning his trifle is gone too. He won't be back.",
            "mild_failure": "Your voice wobbles halfway through. {bunny} pats you on the head. 'Next time,' he says, and gets more crisps.",
            "failure": "{bunny} laughs so hard his ears flop. 'Leave? I live here,' he says. Then he tells everyone what you said.",
            "critical_failure": "{bunny} says 'all right' and leaves. Then he knocks. Then he leaves. Then he knocks. All night. Only you hear it.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"bunny": "gone"}},
            "failure_sets": {"cast": {"bunny": "-2"}, "gloom": "+1"},
        },
    ],
}
