# Sorry We Missed You

EVENT = {
    "id": "post_sorry_we_missed_you",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Sorry We Missed You",
    "description": "A red card: 'Sorry we missed you.' You were in all day, within arm's reach of the door, waiting for exactly this.",
    "options": [
        {
            "label": "Collect it from the depot",
            "description": "Three buses and a footpath.",
            "critical_success": "The depot is so ashamed that the manager hands you the parcel on a cushion with a voucher.",
            "success": "You find it on the first shelf they check. Victory.",
            "mild_success": "They find it, after offering you several other people's.",
            "mild_failure": "The depot is closed for a birthday.",
            "failure": "You've brought the wrong identification. All of it was wrong.",
            "critical_failure": "They give your parcel to someone dressed as you.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "fitness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Lie in wait",
            "description": "Next time you'll be on the step.",
            "critical_success": "You catch the courier mid-card. They're so impressed that they deliver your parcel and two unclaimed hampers.",
            "success": "You fling open the door as the pen touches the card. Caught.",
            "mild_success": "You just see the back of a bright yellow boot as the courier leaves.",
            "mild_failure": "You fall asleep on the step.",
            "failure": "You leap out at the milkman.",
            "critical_failure": "The card appears in your own pocket while you're watching the path. You never sleep easy again.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-XS",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "failure_sets": {
                "flags": ["mood_paranoid"],
            },
        },
        {
            "label": "Write an angry complaint",
            "key": "write_a_stiff_complaint",
            "description": "With underlining.",
            "critical_success": "Your letter is so fine that head office frames it and sends compensation with a hand-written apology.",
            "success": "You get a small refund and the word 'regrettably'.",
            "mild_success": "You get a form letter addressed to 'Dear Valued Doorstep'.",
            "mild_failure": "Your complaint is missed. They leave you a card about it.",
            "failure": "You've complained to the wrong company, who now think you owe them.",
            "critical_failure": "You underline so hard that the pen goes through the paper and ruins the table.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+XS",
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
            },
            "money_lost": {
                "failure": "-XS",
                "critical_failure": "-S",
            },
        },
        {
            "label": "Drive to the depot",
            "description": "Before they can hide it.",
            "critical_success": "You arrive before your own parcel does. The staff are so shaken that they give you a voucher and a chair.",
            "success": "Ten minutes, one signature, one parcel. No buses were involved.",
            "mild_success": "You get it, after circling for somewhere to park.",
            "mild_failure": "You park in the van bay and are told off at length.",
            "failure": "You pass the courier going the other way, with your parcel.",
            "critical_failure": "You reverse into the depot bollard and pay for a new one.",
            "conditions": {
                "flags": ["item_car"],
                "experiences": ["driving"],
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
