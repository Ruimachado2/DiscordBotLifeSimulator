# Locker Thirty-Seven

EVENT = {
    "id": "swim_locker_coin",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Locker Thirty-Seven",
    "description": "Your locker has swallowed your coin and will not open. Your clothes are inside, and the centre closes in a quarter of an hour.",
    "options": [
        {
            "label": "Wiggle the key just right",
            "key": "jiggle_the_key_just_so",
            "description": "Gently, lovingly.",
            "critical_success": "The locker opens and every other locker's coins come pouring out too. Nobody wants them back.",
            "success": "A click, a swing, and there are your trousers. Triumph.",
            "mild_success": "It opens a crack. You extract your clothes one sock at a time.",
            "mild_failure": "The key bends. A man comes with a bigger key, eventually.",
            "failure": "The key snaps. You're charged for a new one and go home in your swimming things and a borrowed hi-vis vest.",
            "critical_failure": "The whole bank of lockers locks in sympathy. Twelve wet strangers turn to look at you.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "failure": "-XS",
            },
        },
        {
            "label": "Shout for the caretaker",
            "description": "Loudly, in trunks.",
            "critical_success": "The caretaker is delighted to be needed and gives you a tour of the boiler room and a biscuit.",
            "success": "He comes at once with the master key. A professional.",
            "mild_success": "He comes, after he's finished his crossword, with your help.",
            "mild_failure": "He's gone home. His deputy has never seen a key.",
            "failure": "He arrives with bolt cutters and cuts the wrong lock first.",
            "critical_failure": "You shout so long that the whole badminton club comes to watch.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "swim_night_swim",
                                "option": "ring_the_emergency_number",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "'You again, from the night you got locked in,' he says, and has the master key out before you finish.",
                    "mild_failure": "He still remembers being got out of bed the night you were locked in, and sends a deputy who has never seen a key.",
                },
            ],
        },
        {
            "label": "Give it a thump",
            "description": "It deserves it.",
            "critical_success": "One blow. The door flies open and the locker never misbehaves again.",
            "success": "It opens. You feel briefly like a film star.",
            "mild_success": "It opens, and your hand will hurt for days.",
            "mild_failure": "Dented locker, sore hand, closed door.",
            "failure": "You're asked to pay for the dent before you're allowed your own trousers.",
            "critical_failure": "You break the hinge and the door falls on your foot.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+S",
            },
            "failure_effects": {
                "health": -15,
            },
            "money_lost": {
                "failure": "-S",
            },
            "failure_sets": {
                "rep": {
                    "appliances": "-1",
                },
            },
        },
    ],
}
