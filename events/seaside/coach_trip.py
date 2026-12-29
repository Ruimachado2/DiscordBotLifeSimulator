# The Coach to Little Bracing

EVENT = {
    "id": "sea_coach_trip",
    "title": "The Coach to Little Bracing",
    "description": (
        "A day trip to the seaside! The forecast says 'brisk', the coach smells of egg sandwiches "
        "and Little Bracing is only four hours away."
    ),
    "options": [
        {
            "label": "Lead the singalong",
            "description": "Take the driver's microphone.",
            "critical_success": "The whole coach sings in harmony and the driver wipes away a tear. A legend of the road.",
            "success": "Everyone joins in. The four hours fly by.",
            "mild_success": "The back half joins in. The front half turns up their noses.",
            "mild_failure": "You only know the chorus, and you sing it nineteen times.",
            "failure": "The coach asks you to stop, by show of hands.",
            "critical_failure": "You are put off at a lay-by and have to catch up with the trip on foot.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"happiness": "-S", "social": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "travel_ferry_karaoke",
                                "option": "sing_a_sea_shanty",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You give them the shanty from the ferry, with gestures. The four hours fly by.",
                    "failure": "The coach has no time for sea shanties and asks you to stop, by show of hands.",
                }
            ],
        },
        {
            "label": "Drive yourself instead",
            "description": "Windows down, your own crisps.",
            "conditions": {"flags": ["item_car"], "experiences": ["driving"]},
            "critical_success": "Empty roads, a parking space right on the front and the sun comes out as you arrive.",
            "success": "You beat the coach by an hour and claim the best bench.",
            "mild_success": "You arrive fine but circle for parking until lunch.",
            "mild_failure": "You follow the coach, which is lost.",
            "failure": "A parking ticket flaps gaily on your windscreen.",
            "critical_failure": "The tide takes an interest in where you parked, and a garage takes an interest in your wallet.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Sleep the whole way",
            "description": "Wake me when there's sea.",
            "critical_success": "You wake as the sea appears, more rested than you have felt in years.",
            "success": "A marvellous nap. You step off fresh.",
            "mild_success": "You doze, with one elbow in somebody's egg sandwich.",
            "mild_failure": "You wake with a crick and a crisp stuck to your cheek.",
            "failure": "You sleep through the whole day and wake on the way home.",
            "critical_failure": "You wake in the coach depot at midnight, wearing a paper hat.",
            "difficulty": "easy",
            "effects": {"stress": "-M", "health": "+S"},
        },
    ],
}
