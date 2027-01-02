# A Gap at the Registry

EVENT = {
    "id": "wed_lunch_hour_registry",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "partner": "dating",
    },
    "weight": 4,
    "title": "A Gap at the Registry",
    "description": "The registry office has had a cancellation: twelve thirty today. {partner} reads the notice in the window, then looks at you out of the corner of their eye.",
    "options": [
        {
            "label": "Do it now",
            "description": "In the clothes you're standing in.",
            "critical_success": "Two strangers from the queue act as witnesses and cry. It's the best lunch hour anyone has ever had.",
            "success": "You're married by one o'clock and have a sandwich to celebrate.",
            "mild_success": "You're married, though the witnesses were in a hurry and one signed as 'Parking'.",
            "mild_failure": "You get to the desk without any identification and the slot passes.",
            "failure": "{partner} rings their mum from the steps, and their mum says absolutely not without a hat. You go home.",
            "critical_failure": "You sit down in somebody else's appointment and spend all afternoon undoing their paperwork.",
            "sets": {
                "partner": "married",
            },
            "effects": {
                "happiness": "+XL",
            },
            "checks": {
                "happiness": 1,
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Ring round for witnesses",
            "description": "Do it properly, quickly.",
            "critical_success": "Everyone comes, somebody brings a cake and the registrar stays for it.",
            "success": "A small, rushed, perfect wedding. You're married.",
            "mild_success": "You're married, with three witnesses, one of whom is in pyjamas.",
            "mild_failure": "Nobody picks up. The slot goes to a couple with their own witnesses.",
            "failure": "Everyone picks up, argues about parking and arrives at two.",
            "critical_failure": "The group chat turns into a row about who was asked first. No wedding today.",
            "sets": {
                "partner": "married",
            },
            "effects": {
                "happiness": "+L",
                "social": "+M",
                "money": "-S",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Say you want the big day",
            "description": "With the marquee and everything.",
            "critical_success": "{partner} is delighted and starts a scrapbook. You've never seen them happier.",
            "success": "They agree. Someday, properly.",
            "mild_success": "They agree, a little sadly.",
            "mild_failure": "They say 'if you say so'.",
            "failure": "They think you're putting it off.",
            "critical_failure": "They think you don't want to at all, and it takes a week to mend.",
            "effects": {
                "happiness": "+S",
                "stress": "-S",
            },
            "checks": {
                "stress": -1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Buy lunch instead",
            "description": "Sandwiches are also a commitment.",
            "critical_success": "The lunch deal of dreams: all your favourites.",
            "success": "A good sandwich with good company.",
            "mild_success": "They're out of the nice ones.",
            "mild_failure": "{partner} gives you a long look over the crisps.",
            "failure": "You eat in silence.",
            "critical_failure": "A gull takes the lot on the registry steps.",
            "effects": {
                "stress": "-XS",
                "happiness": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
