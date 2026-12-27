# The Fence Chat

EVENT = {
    "id": "neighbour_fence_chat",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Fence Chat",
    "description": (
        "You step into the garden to put out one bag of rubbish. Your "
        "neighbour Margaret is at the fence, holding a trowel, and says "
        "'Oh good, you're here.'\n\n"
        "She has a lot to say about drains. You have somewhere to be, "
        "which is nowhere in particular, but still."
    ),
    "options": [
        {
            "label": "Listen properly",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "neighbour_roast_drain_inquiry",
                            },
                        ],
                    },
                    "mild_success": "Margaret has heard about the drain inquiry and wants your side. It's an hour, at least.",
                    "success": "Margaret has heard about the drain inquiry. You listen gravely and she decides you're innocent after all.",
                    "failure": "Margaret wants to talk about what went down the drains that Sunday. The bag leaks onto your shoe the whole time.",
                },
                {
                    "conditions": {
                        "flags": [
                            "war_peace",
                        ],
                    },
                    "mild_success": "Margaret moves on from drains to what the aliens put down theirs.",
                    "success": "Margaret tells you that since the peace party the aliens have the best drains on the street. You're one of the good ones.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_runaway_gazebo",
                                "option": "grab_a_leg",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Margaret wants the whole story of the gazebo, and then tells it back to you with more drains in. You go down well.",
                },
            ],
            "description": "Nod in all the right places.",
            "critical_success": "Margaret is so pleased to be heard that she hands you a jar of her plum jam and a tip that saves you a fortune on the boiler.",
            "success": "You learn a lot about drains. Margaret goes home glowing and says you are 'one of the good ones'.",
            "mild_success": "It takes forty minutes, but Margaret leaves happy. You leave with a vague understanding of gutters.",
            "mild_failure": "You nod so long your neck aches. Margaret has moved on from drains to a cousin you have never met.",
            "failure": "You get stuck at the fence for two hours. The rubbish bag leaks onto your shoe the whole time.",
            "critical_failure": "Margaret finishes drains and starts on the council. You are there until the street lights come on.",
            "checks": {"social": 1, "health": 1},
            "effects": {"social": "+M", "stress": "+XS"},
        },
        {
            "label": "Make a polite escape",
            "description": "A phone call is coming. Any minute now.",
            "critical_success": "You say 'is that my phone?' and it actually rings. Margaret says, 'Go on, then' and means it.",
            "success": "You say you have something on the hob. Margaret waves you off and you get away in seconds.",
            "mild_success": "You escape, but Margaret calls after you about the drains till you reach the front door.",
            "mild_failure": "Your excuse is a bit thin. Margaret says 'I'll wait' and does.",
            "failure": "You say the oven is on. Margaret says she will come round and have a look at it.",
            "critical_failure": "You pretend to be on a call and Margaret stands by the window of your house until you finish. Which you cannot.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-S", "social": "-XS"},
        },
        {
            "label": "Bring out a chair",
            "description": "If you can't win, get comfortable.",
            "critical_success": "You and Margaret share a pot of tea over the fence and a long afternoon. It is the nicest chat you have had in months.",
            "success": "You settle down with a cuppa and get into it. Margaret turns out to be funny, in a slow and sideways way.",
            "mild_success": "The chair is lovely but the fence is high, so you only see the top of Margaret's hat.",
            "mild_failure": "The chair has a wobbly leg. You spend the chat leaning at an angle that Margaret finds hilarious.",
            "failure": "The chair collapses at the word 'sewage'. Margaret keeps going while you lie in the flower bed.",
            "critical_failure": "You fall asleep in the chair. You wake up at dusk, and Margaret is still there, mid-sentence.",
            "checks": {"happiness": 1},
            "money_lost": {"failure": "-XS"},
            "effects": {"happiness": "+S", "social": "+S"},
        },
        {
            "label": "Change the subject",
            "description": "Ask about her tomatoes. Everyone has tomatoes.",
            "critical_success": "Margaret lights up. The tomatoes are a triumph, and you leave with a bag of them and a rare feeling of having won.",
            "success": "The tomatoes work. Margaret chats about them for ten pleasant minutes and drains are forgotten.",
            "mild_success": "Margaret talks about tomatoes for a while, then comes back to drains with a bridge: 'Speaking of water...'",
            "mild_failure": "Her tomatoes have blight. You've started a tragedy. She goes quiet and sad.",
            "failure": "Margaret has no tomatoes. She asks why you thought she did. It's a long story.",
            "critical_failure": "You ask about the wrong plants and learn she has fallen out with the whole allotment society. For an hour.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+S", "stress": "-XS"},
        },
    ],
}
