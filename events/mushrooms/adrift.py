# The way out if the story is ever lost (nobody voting for a week drops the
# booked card). Never booked, no conditions, and every result goes home.

HOME = {
    "place": "home",
    "flags": ["-shroom_teaspoon_owes", "-shroom_wedding_favour"],
}

EVENT = {
    "id": "shroom_adrift",
    "title": "Adrift in the Purple",
    "place": "toadstool_dream",
    "description": (
        "You have forgotten what you were doing. You are sitting on a floating armchair in a pale purple fog, and you cannot remember who you were meant to see.\n\nVery far off, somebody is making toast. It smells exactly like home."
    ),
    "options": [
        {
            "label": "Paddle towards the toast",
            "description": "Armchairs steer badly, but they do steer.",
            "critical_success": "You glide in like a swan and wake up refreshed, with a lovely appetite.",
            "success": "You follow the smell all the way up and wake in the woods.",
            "mild_success": "You get there, a bit at a time, and wake with a leaf in your mouth.",
            "mild_failure": "You go the wrong way twice before you wake, chilly.",
            "failure": "The armchair sinks. You wake with a jolt, soaked in dew.",
            "critical_failure": "The toast burns. You wake shouting, with a beetle up your sleeve.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": HOME,
            "failure_sets": HOME,
        },
        {
            "label": "Shout for help",
            "description": "Somebody might be passing.",
            "critical_success": "A very kind dog walker hauls you up out of the dream and shares a flask of tea.",
            "success": "Somebody shakes your shoulder. It's a dog walker. You're back.",
            "mild_success": "A dog licks you awake. It's something.",
            "mild_failure": "Only your own echo answers, rudely. You wake eventually.",
            "failure": "A whole rambling club finds you mid-yell. You're awake now, very awake.",
            "critical_failure": "You're still shouting when you wake, in front of a school nature trip.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "failure_effects": {"social": "-S"},
            "sets": HOME,
            "failure_sets": HOME,
        },
        {
            "label": "Lie back and wait it out",
            "description": "It has to wear off some time.",
            "critical_success": "You have the best nap of your life and wake without a worry in the world.",
            "success": "You drift, you doze, you wake up in the woods feeling rested.",
            "mild_success": "It wears off slowly. You walk home at a gentle pace.",
            "mild_failure": "You wake at dusk with a stiff back and a damp seat.",
            "failure": "You wake in the dark and take hours to find the path.",
            "critical_failure": "You wake to find a snail trail across your entire face.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": HOME,
            "failure_sets": HOME,
        },
    ],
}
