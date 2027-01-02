# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   disaster_start_one_snail [disasters/start_one_snail.py]: adopt_the_snail on a win (in 7 to 18 days)
# --- End of story links ---

# Gordon, the adopted snail, needs you.

EVENT = {
    "id": "disaster_gordon_escapes",
    "title": "Gordon Is Not in His Jar",
    "conditions": {
        "pets": {
            "min": 1,
        },
    },
    "after": {
        "event": "disaster_start_one_snail",
        "option": "adopt_the_snail",
        "outcome": "win",
        "in_days": [
            7,
            18,
        ],
    },
    "description": "Gordon's jar is empty. A silvery trail leads out of the window, down the path and towards the road. For a snail, he has gone a very long way: he's already by the gate.",
    "options": [
        {
            "label": "Follow the trail",
            "description": "He can't have got far.",
            "critical_failure": "You follow it for three miles. It was a different snail. Gordon was on your hat.",
            "failure": "You crawl after him with your nose to the path and bump into the postman's knees.",
            "mild_failure": "You find him an hour later, pretending to be a pebble.",
            "mild_success": "There he is, having a little rest. Home you both go.",
            "success": "You find him leading a tiny parade, and he comes home by himself.",
            "critical_success": "He leads you to a lost purse under the hedge. Good boy, Gordon.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "money": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Put out lettuce and wait",
            "description": "He knows where home is.",
            "critical_failure": "Every snail in the county comes for the lettuce. You can't tell which one is him.",
            "failure": "The lettuce is taken. No Gordon.",
            "mild_failure": "He comes back at four in the morning and acts as if you're the one out late.",
            "mild_success": "By teatime he's in the jar with a mouthful of salad.",
            "success": "He returns, fat, happy and clearly grateful.",
            "critical_success": "He comes back with a friend who nibbles the garden's weeds until they look like lace. It's never looked better.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Let him go exploring",
            "key": "let_him_find_himself",
            "description": "Snails have journeys too.",
            "critical_failure": "He returns leading an army. They remember that you didn't look.",
            "failure": "You miss him terribly and talk to the empty jar.",
            "mild_failure": "He's away a week and comes back with a chipped shell and no explanation.",
            "mild_success": "He waves an eye from the wall and stays outdoors. It suits him.",
            "success": "He visits the windowsill every evening. It works well for you both.",
            "critical_success": "A neighbour finds him and is so charmed that they start paying for visits.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "intelligence": "+S",
                "money": "+XS",
            },
            "failure_effects": {
                "happiness": "-M",
            },
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
    ],
    "once": True,
}
