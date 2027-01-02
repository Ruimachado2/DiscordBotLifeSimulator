# Between seven and nine.

EVENT = {
    "id": "small_delivery_window",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "weight": 1.5,
    "title": "Between 7am and 9pm",
    "description": "Your parcel will arrive between 7am and 9pm. You have been by the door for six hours. You really need the loo.",
    "options": [
        {
            "label": "Make a dash for it",
            "description": "Forty seconds at most.",
            "critical_failure": "The card says 'we missed you'. The parcel is now at a depot on an island.",
            "failure": "You hear the van leave mid-flush.",
            "mild_failure": "You open the door in time to see them drive off, then come back an hour later.",
            "mild_success": "You catch them, trousers not quite right.",
            "success": "In and out. The bell rings as you reach the door.",
            "critical_success": "Not only do you make it, the driver gives you a spare parcel of biscuits.",
            "effects": {
                "stress": "-M",
            },
            "checks": {
                "fitness": 1,
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Hold it",
            "description": "Heroically.",
            "critical_failure": "It arrives at 8.59. You didn't last that long.",
            "failure": "Nine o'clock comes. No parcel. No dignity.",
            "mild_failure": "It comes, for next door.",
            "mild_success": "It arrives, just as your eyes start to water.",
            "success": "It arrives early. Sweet relief.",
            "critical_success": "It arrives at once, and it's twice what you ordered.",
            "effects": {
                "happiness": "+S",
            },
            "checks": {
                "health": 1,
            },
            "failure_effects": {
                "health": "-XS",
                "stress": "+S",
            },
        },
        {
            "label": "Pin a detailed note to the door",
            "description": "With a diagram.",
            "critical_failure": "The driver follows the diagram and posts your parcel down the chimney.",
            "failure": "The note blows away. So does your chance.",
            "mild_failure": "The driver corrects your spelling and leaves.",
            "mild_success": "The parcel is behind the bin, as instructed.",
            "success": "Perfectly delivered while you bathe.",
            "critical_success": "The driver frames your note and gives you priority for ever.",
            "effects": {
                "intelligence": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
