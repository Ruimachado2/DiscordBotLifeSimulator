# The Tea Dance

EVENT = {
    "id": "twilight_tea_dance",
    "stages": [
        "senior",
    ],
    "title": "The Tea Dance",
    "description": "Thursday's tea dance is short of partners, and the woman with the clipboard has spotted you. The band is one accordion and a man with strong opinions about speed.",
    "options": [
        {
            "label": "Take to the floor",
            "description": "An old ballroom dance, or something like it.",
            "critical_success": "The floor clears to watch you, and the accordion weeps.",
            "success": "You glide, you turn and you don't tread on a soul.",
            "mild_success": "You manage a dignified shuffle in time, mostly.",
            "mild_failure": "You and your partner both try to lead.",
            "failure": "Your hip makes a noise the whole hall hears.",
            "critical_failure": "You go down like a deckchair and take the cake table with you.",
            "effects": {
                "happiness": "+L",
                "fitness": "+S",
            },
            "failure_effects": {
                "health": "-M",
                "happiness": "-S",
            },
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Take charge of the tea urn",
            "description": "Somebody has to.",
            "critical_success": "Your tea is so good that the hall passes round a hat for you.",
            "success": "Everyone says it's the best cup they've had since the Jubilee.",
            "mild_success": "The tea is fine, if a bit orange.",
            "mild_failure": "You run out of milk at the crucial moment.",
            "failure": "The urn floods the dance floor during the waltz.",
            "critical_failure": "You trip the fuse, the lights and the accordion man's temper.",
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Argue about the speed",
            "key": "argue_about_the_tempo",
            "description": "It is too slow.",
            "critical_success": "The band speeds up, the dancers come alive and you're made honorary conductor.",
            "success": "He grudgingly agrees and it's much better.",
            "mild_success": "He plays it slightly faster, once.",
            "mild_failure": "He plays even slower, staring at you.",
            "failure": "He packs up and everyone looks at you.",
            "critical_failure": "It becomes a feud that will outlive both of you.",
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": 20,
                "social": "-S",
            },
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Sit out and eat the biscuits",
            "description": "Strategically.",
            "critical_success": "You find a ten pound note under the biscuit tin and nobody claims it.",
            "success": "A delightful afternoon of custard creams and gossip.",
            "mild_success": "You get the plain ones.",
            "mild_failure": "Someone makes you hold all the handbags.",
            "failure": "You're made to judge a waltz and offend both couples.",
            "critical_failure": "You choke on a wafer and the music stops to help.",
            "effects": {
                "happiness": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
