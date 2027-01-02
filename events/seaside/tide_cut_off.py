# Cut Off

EVENT = {
    "id": "sea_cut_off_by_tide",
    "title": "Cut Off",
    "description": "You looked up from a particularly good rock pool and found the sea all the way round. Your rock is small, dry for now, and already occupied by a crab.",
    "options": [
        {
            "label": "Wade for it",
            "description": "Trousers rolled.",
            "critical_success": "You stride ashore like a legend, holding your shoes high, and find a fiver floating by.",
            "success": "Wet to the knees and none the worse.",
            "mild_success": "Wet to the middle and grumbling.",
            "mild_failure": "You lose a shoe to the sea.",
            "failure": "You're knocked flat and come up with a mouthful of bay and no loose change.",
            "critical_failure": "The current takes you, your shoes, your wallet and your phone on a long tour, and brings back only you, somewhat battered.",
            "critical_failure_effects": {"health": -20},
            "effects": {
                "fitness": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -20,
                "stress": 15,
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "money_lost": {"failure": "-S", "critical_failure": -180},
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Wave for the lifeboat",
            "description": "With dignity.",
            "critical_success": "They arrive with cocoa and a camera, and your calm wave makes the front of their fundraising calendar, for a fee.",
            "success": "They're kind, quick and only laugh a bit.",
            "mild_success": "They arrive after tea.",
            "mild_failure": "They think you're just being friendly and wave back.",
            "failure": "The whole promenade turns out to watch you be rescued.",
            "critical_failure": "They rescue the crab first.",
            "effects": {
                "stress": "-S",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+M",
                "health": "-XS",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Sit it out with the crab",
            "description": "Six hours or so.",
            "critical_success": "The crab shows you a crevice with a long-lost ring in it. You part as equals.",
            "success": "You have a peaceful afternoon and much to think about.",
            "mild_success": "You doze, cold but safe.",
            "mild_failure": "The crab wants the higher bit.",
            "failure": "The crab pinches you every time you move.",
            "critical_failure": "The tide comes higher than either of you expected, and you stand all night.",
            "effects": {
                "intelligence": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "health": -20,
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Climb the cliff",
            "description": "It's not that steep.",
            "critical_success": "You climb up like a goat to applause from the top, and feel marvellous for a week.",
            "success": "Up you go and over the fence.",
            "mild_success": "You get up, minus the seat of your trousers.",
            "mild_failure": "You reach a ledge and stay there a while.",
            "failure": "You slide back down on your front.",
            "critical_failure": "You get nearly to the top, grab a tuft of grass and the grass comes too. It's all the way down. The crab moves aside just in time.",
            "deadly": "Fell off the cliff in full view of an unhelpful crab",
            "effects": {
                "fitness": "+L",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -25,
            },
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
                "health": 1,
            },
        },
    ],
}
