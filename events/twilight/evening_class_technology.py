# The Video Call

EVENT = {
    "id": "twilight_video_call",
    "stages": [
        "senior",
    ],
    "title": "The Video Call",
    "description": "You've been sent a link and told to 'just click it'. Several faces are waiting on the other side, and one of them is the chair of the walking group.",
    "options": [
        {
            "label": "Click it boldly",
            "description": "What can go wrong?",
            "critical_success": "You appear in perfect light, chair the meeting and are admired by all.",
            "success": "You're in, you can hear and you can be heard.",
            "mild_success": "You're in, but only your forehead.",
            "mild_failure": "You're on mute and nobody can read your lips.",
            "failure": "You've somehow turned your face into a potato and can't turn it back.",
            "critical_failure": "You broadcast yourself in your vest to the entire county.",
            "effects": {
                "intelligence": "+S",
                "social": "+M",
            },
            "failure_effects": {
                "stress": 20,
                "social": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Ring them on the telephone",
            "description": "The proper way.",
            "critical_success": "They hold the phone to the screen and you win every argument, because nobody can see you or stop you.",
            "success": "It works beautifully and you do your ironing at the same time.",
            "mild_success": "You hear about half of it.",
            "mild_failure": "You're put face down on the table and forgotten.",
            "failure": "You get the busy signal for an hour.",
            "critical_failure": "You ring the wrong number and agree to double glazing.",
            "effects": {
                "social": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Walk round to the chair's house",
            "description": "Appear on the screen beside them.",
            "critical_success": "You arrive with cake and the others are so jealous they cancel the software for good.",
            "success": "You join from the chair's sofa with a nice cup of tea.",
            "mild_success": "You arrive for the last five minutes.",
            "mild_failure": "There's no one in: they're on a call from somewhere else.",
            "failure": "It pours, and you sit there on camera, dripping.",
            "critical_failure": "You trip over the cable and end the meeting for everyone.",
            "effects": {
                "fitness": "+S",
                "social": "+M",
            },
            "failure_effects": {
                "health": -15,
                "social": "-S",
            },
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Pretend your internet is broken",
            "description": "An old and trusted excuse.",
            "critical_success": "You enjoy a secret afternoon off, and the notes from the meeting show they forgot all about your fee.",
            "success": "You have a lovely quiet nap.",
            "mild_success": "They believe you, mostly.",
            "mild_failure": "The chair comes round to fix it.",
            "failure": "Someone saw you in the window eating crisps.",
            "critical_failure": "You're elected secretary in your absence and can't refuse.",
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
                "social": "-S",
            },
            "conduct": "shifty",
            "money_gained": {
                "critical_success": "+XS",
            },
        },
    ],
}
