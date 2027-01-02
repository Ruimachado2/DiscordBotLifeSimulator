# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   bus_route_with_your_name [public_transport/route_with_your_name.py]: guide on a win (in 3 days)
# --- End of story links ---

# The Driver Is New

EVENT = {
    "id": "bus_new_driver",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Driver Is New",
    "description": "The bus stops at a junction and stays there. The driver turns round, pale, and asks the passengers if anyone knows the way.\n\nHe has a map of the Isle of Wight. This is not the Isle of Wight.",
    "options": [
        {
            "label": "Guide him from the front",
            "description": "Left at the chip shop.",
            "critical_success": "You steer the whole route from memory with such flair that the passengers give you a standing ovation, carefully.",
            "success": "You get everyone home, and only one of them by way of the garden centre.",
            "mild_success": "You get the bus there in the end, after two goes at the roundabout.",
            "mild_failure": "You guide him confidently into a dead-end street. It takes nine goes to turn round.",
            "failure": "You send the bus down a farm track. Everyone has to push, and they know who to thank.",
            "critical_failure": "'Left!' you cry, and left he goes, off the end of the little pier into the deep end of the duck pond. Everyone swims out but you, who stayed to fold the map.",
            "key": "guide",
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "deadly": "Directed a bus into a very deep duck pond",
        },
        {
            "label": "Take the wheel yourself",
            "description": "You can drive. How different can it be?",
            "critical_success": "You handle the bus like a swan on a lake. The driver asks you to sign his map.",
            "success": "You bring it home smoothly, and the driver is so relieved he hands you his sandwiches.",
            "mild_success": "You get it there, knocking over one post on the way.",
            "mild_failure": "You stall it eight times. An old man begins timing you aloud.",
            "failure": "You drive into a letterbox, and the bus company sends you the bill.",
            "critical_failure": "You take the mirrors off six parked vans in a row. Six drivers would like a word.",
            "conditions": {
                "experiences": ["driving"],
            },
            "checks": {
                "intelligence": 1,
                "stress": -1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": 20,
            },
            "money_lost": {
                "failure": "-M",
                "critical_failure": "-L",
            },
        },
        {
            "label": "Get off and walk",
            "description": "Fresh air never got lost.",
            "critical_success": "You find a short cut nobody has ever written down, and a blackberry bush at the height of its powers.",
            "success": "A pleasant walk. You arrive well before the bus does.",
            "mild_success": "A long walk, but your legs feel smug about it.",
            "mild_failure": "It drizzles the whole way, and the bus passes you, waving.",
            "failure": "You get lost with considerably less comfort than the passengers.",
            "critical_failure": "You walk in a huge circle and end up getting on the same bus, to sarcastic applause.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+M",
            },
            "failure_effects": {
                "happiness": "-S",
                "stress": "+S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "bus_bus_strike_day", "option": "walk_it", "outcome": "win"}
                        ]
                    },
                    "success": "You learnt the back ways on the day of the strike. You arrive well before the bus does.",
                    "failure": "You try your strike-day short cut. It was only ever short going the other way.",
                },
            ],
        },
    ],
}
