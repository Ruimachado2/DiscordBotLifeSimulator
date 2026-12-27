# The Day No Bus Came

EVENT = {
    "id": "bus_bus_strike_day",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Day No Bus Came",
    "description": "All the buses are on strike over who gets the last custard cream at the depot. You need to be on the other side of town, and it is a long way for legs.",
    "options": [
        {
            "label": "Walk it",
            "description": "One foot, then the other.",
            "critical_success": "You discover you love walking. You arrive early, pink and unstoppable.",
            "success": "A brisk trek and a real sense of achievement.",
            "mild_success": "You get there, on one good foot.",
            "mild_failure": "You get there so late that there's no point having gone.",
            "failure": "Blisters on blisters. You sit on a wall and reconsider everything.",
            "critical_failure": "You walk the wrong way for two hours and ruin your shoes on the ring road.",
            "checks": {
                "fitness": 1,
                "health": 1,
            },
            "effects": {
                "fitness": "+M",
                "health": "+S",
            },
            "failure_effects": {
                "stress": "+S",
                "health": "-S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Drive, and give lifts",
            "description": "You're the number 9 now.",
            "critical_success": "Your passengers insist on chipping in handsomely, and one brings you a cake.",
            "success": "A full car, good chat and petrol money from everyone.",
            "mild_success": "They all get there. One of them leaves a kipper under the seat.",
            "mild_failure": "Each passenger wants a different end of town.",
            "failure": "You scrape the car reversing for the fifth one.",
            "critical_failure": "A passenger insists he knows a short cut. The car is now in a hedge.",
            "conditions": {
                "flags": ["item_car"],
                "experiences": ["driving"],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+L",
            },
            "money_gained": {
                "success": "+S",
                "critical_success": "+M",
            },
            "money_lost": {
                "failure": "-S",
                "critical_failure": "-L",
            },
        },
        {
            "label": "Take biscuits to the picket line",
            "description": "End it at the source.",
            "critical_success": "Your custard creams end the dispute in minutes. Drivers toot at you for the rest of your life.",
            "success": "They share the biscuits and go back to work by lunchtime.",
            "mild_success": "They eat the biscuits and agree to think about it.",
            "mild_failure": "You brought bourbons. There's now a second dispute.",
            "failure": "You're drawn into the talks and are still there at midnight.",
            "critical_failure": "You eat one on the way. The count is odd and the strike is extended a month, in your name.",
            "checks": {
                "social": 1,
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "social": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
            "sets": {
                "rep": {
                    "council": "+1",
                },
            },
        },
    ],
}
