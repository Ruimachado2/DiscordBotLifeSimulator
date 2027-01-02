# The Fox with Manners

EVENT = {
    "id": "pet_fox_at_the_door",
    "title": "The Fox with Manners",
    "description": "A fox is sitting on the doorstep with a single glove in its mouth. It isn't your glove. It waits.",
    "options": [
        {
            "label": "Accept the glove",
            "description": "Politely.",
            "critical_success": "Next morning the other glove is on the step, full of coins. You don't ask questions.",
            "success": "The fox bows slightly and trots off, pleased.",
            "mild_success": "It lets you have the glove for a minute.",
            "mild_failure": "It takes the glove back, offended by your tone.",
            "failure": "A very cross cyclist arrives looking for the glove.",
            "critical_failure": "The glove's owner is your neighbour, and they think you've had it all winter.",
            "effects": {
                "happiness": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "standing": {
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
        },
        {
            "label": "Offer it a sausage",
            "description": "Fair's fair.",
            "critical_success": "You become the fox's favourite, and it keeps every other pest away from your home.",
            "success": "It takes the sausage with great delicacy.",
            "mild_success": "It takes half and leaves you the rest, as manners require.",
            "mild_failure": "It sniffs the sausage and sighs.",
            "failure": "It takes the sausage and your slipper.",
            "critical_failure": "Eleven foxes now expect breakfast.",
            "effects": {
                "happiness": "+S",
                "stress": "-S",
                "money": "-XS",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "conduct": "kind",
        },
        {
            "label": "Follow it",
            "description": "In your socks.",
            "critical_success": "It leads you to a very old purse nobody is coming back for, a lovely view and a patch of wild strawberries.",
            "success": "You have a brisk, magical walk round the back of everything.",
            "mild_success": "You follow it as far as the recycling centre.",
            "mild_failure": "It loses you at the first hedge.",
            "failure": "You're stuck in a fence until a dog walker helps.",
            "deadly": "Followed a fox into a stream to see what it wanted",
            "critical_failure": "It leads you into a stream, much deeper and faster than it looked, and watches with interest until the water carries you out of sight. It keeps the other glove.",
            "effects": {
                "fitness": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -20,
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
        },
        {
            "label": "Shut the door quietly",
            "description": "Not today.",
            "critical_success": "When you peek out, it has left you a perfectly good umbrella.",
            "success": "It takes the hint with dignity.",
            "mild_success": "It waits an hour before going.",
            "mild_failure": "It looks at you through the letterbox.",
            "failure": "It howls until the whole street complains.",
            "critical_failure": "It moves in under the step with its family and its gloves.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "standing": {
                "failure": {
                    "neighbours": "-1",
                },
            },
            "difficulty": "easy",
        },
    ],
}
