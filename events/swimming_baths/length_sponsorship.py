# The Sponsored Swim

EVENT = {
    "id": "swim_sponsored_lengths",
    "title": "The Sponsored Swim",
    "description": "The baths want a new hoist, and there's a sponsorship form going round. You've already signed your name at the top in large, confident letters.",
    "options": [
        {
            "label": "Swim a hundred lengths",
            "description": "Slowly, but all of them.",
            "critical_success": "A hundred and four! The sponsors double their money and the baths name a float after you.",
            "success": "You finish to applause and a big round total.",
            "mild_success": "You manage sixty and they pay pro rata.",
            "mild_failure": "You manage nine.",
            "failure": "Cramp strikes in the deep end.",
            "critical_failure": "You're hauled out by a pensioner while your sponsors watch.",
            "effects": {
                "fitness": "+L",
                "happiness": "+M",
            },
            "failure_effects": {
                "health": "-M",
                "happiness": "-S",
            },
            "standing": {
                "success": {
                    "neighbours": "+1",
                },
                "critical_success": {
                    "neighbours": "+1",
                    "council": "+1",
                },
            },
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
            "conduct": "kind",
        },
        {
            "label": "Collect the pledges instead",
            "description": "Knock on every door.",
            "critical_success": "You raise enough for two hoists and the whole town shakes your hand.",
            "success": "A splendid total. Nobody said no.",
            "mild_success": "A modest total in small change.",
            "mild_failure": "You're told about money troubles for an hour a door.",
            "failure": "You lose the form and have to start again.",
            "critical_failure": "You lose the form and the money, and have to make it up yourself.",
            "effects": {
                "social": "+L",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+M",
            },
            "money_lost": {
                "critical_failure": "-L",
            },
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
                "critical_failure": {
                    "neighbours": "-2",
                },
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Swim two lengths very stylishly",
            "description": "Quality counts.",
            "critical_success": "Your stroke is so beautiful that someone pledges fifty pounds on the spot.",
            "success": "Two perfect lengths and a bow.",
            "mild_success": "One and a half, stylishly.",
            "mild_failure": "You swallow the second length.",
            "failure": "You collide with the lane rope.",
            "critical_failure": "You surface without your costume.",
            "effects": {
                "fitness": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "happiness": "-M",
                "stress": "+S",
            },
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Quietly pay your own pledge",
            "description": "Call it even.",
            "critical_success": "The manager is so touched he gives you a month of free swims and some of the money back.",
            "success": "Honour is satisfied and you stay dry.",
            "mild_success": "You feel only a little sheepish.",
            "mild_failure": "They put your name under 'did not swim'.",
            "failure": "You overpay, and there's no asking for it back.",
            "critical_failure": "You're photographed handing over money in your coat and labelled 'Splash Cheat'.",
            "effects": {
                "stress": "-S",
                "money": "-S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "money_lost": {
                "failure": "-S",
            },
            "difficulty": "easy",
        },
    ],
}
