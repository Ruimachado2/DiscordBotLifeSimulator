# The Field Becomes a Lake

EVENT = {
    "id": "camp_field_becomes_lake",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Field Becomes a Lake",
    "description": "It has rained for two days. Your tent is now next to a lake, and a neighbouring family's cool box has just floated past.",
    "options": [
        {
            "label": "Dig a trench",
            "description": "With a tent peg and a saucepan lid.",
            "critical_success": "Your trench saves the whole field. People collect money for you, and a man calls you a genius.",
            "success": "The water goes round you and into someone who was rude to you earlier.",
            "mild_success": "It helps a bit. The puddle in your porch is now merely a puddle.",
            "mild_failure": "You dig the trench the wrong way and send the lake into your tent.",
            "failure": "You hit the shower block's water pipe.",
            "critical_failure": "The bank gives way and you, the tent and the saucepan lid go downhill together, then over the weir. The saucepan lid is recovered.",
            "checks": {
                "fitness": 1,
                "intelligence": 1,
            },
            "effects": {
                "fitness": "+S",
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "failure_effects": {
                "health": "-S",
            },
            "failure_sets": {
                "flags": ["mood_soggy"],
            },
            "deadly": "Sailed away down a hillside of mud",
        },
        {
            "label": "Embrace it",
            "description": "Wellies off. You live in the water now.",
            "critical_success": "You start a boat race in the mud that is so much fun it happens every year, with your name on the cup.",
            "success": "Splashing about, you have the best day of the whole trip.",
            "mild_success": "Fun for an hour, then very, very cold.",
            "mild_failure": "You're the only one embracing it. People take photos.",
            "failure": "You slide into the warden's awning and bring it down.",
            "critical_failure": "Something in the water nibbles you and you catch a streaming cold besides.",
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "failure_effects": {
                "health": "-S",
            },
            "sets": {
                "flags": ["mood_soggy"],
            },
            "failure_sets": {
                "flags": ["mood_soggy"],
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "dare_paddling_pool_breath",
                                "option": "face_down_no_fear",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You've had plenty of practice in eight inches of water, and now it's finally deep. Best day of the trip.",
                    "failure": "You try your breath-holding trick face down by the warden's awning, and bring the awning down.",
                },
            ],
            "critical_failure_effects": {"health": -30},
        },
        {
            "label": "Drive to a hotel",
            "description": "Give up with pride, and the heater on.",
            "critical_success": "The hotel has had a cancellation and upgrades you to the suite with two baths.",
            "success": "Dry towels, a kettle, a real bed. You have no regrets.",
            "mild_success": "The room smells of soup, but it's dry.",
            "mild_failure": "The car gets stuck and three strangers push you out while you sit inside.",
            "failure": "The hotel's full and you sleep in the car, steaming gently.",
            "critical_failure": "You drive backwards into the camp's flagpole and have to pay to fix it.",
            "conditions": {
                "flags": ["item_car"],
                "experiences": ["driving"],
            },
            "effects": {
                "money": "-S",
                "health": "+M",
                "stress": "-M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Float out in the bath",
            "description": "You've had practice.",
            "critical_success": "You ferry three families to dry ground and they insist on paying the fare.",
            "success": "You sail across the field in a tin bath from the shower block, steering by leaning. Pure technique.",
            "mild_success": "You get across, sitting in two inches of water.",
            "mild_failure": "The bath spins slowly for an hour.",
            "failure": "It's a much slower bath on grass. You walk it, wet.",
            "critical_failure": "You shoot down the slope into the warden's awning.",
            "conditions": {
                "happened": [
                    {
                        "event": "dare_bathtub_luge",
                        "option": "ride_the_bath_lying_down",
                        "outcome": "win",
                    },
                ],
            },
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "failure_effects": {
                "health": -15,
            },
            "failure_sets": {
                "flags": ["mood_soggy"],
            },
        },
    ],
}
