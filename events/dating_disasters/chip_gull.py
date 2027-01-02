# A Gull on the Bench

EVENT = {
    "id": "date_chip_gull",
    "stages": ["teen", "young_adult"],
    "conditions": {
        "partner": "single",
    },
    "weight": 2.5,
    "title": "A Gull on the Bench",
    "description": "On the sea front a gull is working its way along the benches. It is eyeing your chips, and those of the person beside you.",
    "options": [
        {
            "label": "Form an alliance",
            "description": "Back to back, chips in the middle.",
            "critical_success": "You chase the gull away so magnificently that a pensioner applauds. You leave the bench as a couple.",
            "success": "Not one chip is lost. You agree to meet for more chips, and soon you're a couple.",
            "mild_success": "You lose a few chips but gain a date, and then quite a lot of dates.",
            "mild_failure": "The gull gets both portions. They blame your side.",
            "failure": "You flap your coat and send their chips into the sea.",
            "critical_failure": "The gull brings friends. The two of you flee in opposite directions.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "checks": {
                "fitness": 1,
                "social": 1,
            },
        },
        {
            "label": "Offer your chips as a sacrifice",
            "description": "Save theirs.",
            "critical_success": "They share theirs with you, one at a time, until sunset. You two are a couple now.",
            "success": "They're touched and buy you a fresh portion, and you end up going out together.",
            "mild_success": "The gull takes the lot, but they let you have the scraps and their company from then on.",
            "mild_failure": "The gull takes your chips, then theirs for pudding.",
            "failure": "The gull doesn't want your offering at all.",
            "critical_failure": "You fling the chips at the gull and hit your bench companion instead.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "conduct": "kind",
            "effects": {
                "happiness": "+M",
            },
            "checks": {
                "happiness": 1,
            },
        },
        {
            "label": "Stare the gull down",
            "description": "Do not blink.",
            "critical_success": "The gull looks away, then leaves town.",
            "success": "It backs off with what's left of its pride.",
            "mild_success": "It settles for a neighbouring bench.",
            "mild_failure": "You blink. One chip goes.",
            "failure": "The gull wins and you both know it.",
            "critical_failure": "It takes the chip from your mouth.",
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "difficulty": "hard",
            "checks": {
                "stress": -1,
            },
        },
        {
            "label": "Eat very fast",
            "description": "No chips, no problem.",
            "critical_success": "Gone in eight seconds. A man from a newspaper takes your name.",
            "success": "Finished before the gull could plan.",
            "mild_success": "You finish them, hiccuping.",
            "mild_failure": "You burn your mouth and drop half.",
            "failure": "You inhale a crispy bit and cough all the way home.",
            "critical_failure": "You get hiccups that last until Sunday.",
            "effects": {
                "health": "-XS",
                "happiness": "+M",
            },
            "checks": {
                "health": 1,
            },
        },
    ],
}
