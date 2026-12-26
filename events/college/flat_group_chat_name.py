# The Flat Group Chat Name

EVENT = {
    "id": "college_flat_group_chat_name",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The Flat Group Chat Name",
    "description": (
        "Your halls flat's group chat is called 'Flat 4B' and everyone agrees that "
        "is boring. Someone changed it to 'Flat 4B (Rats)' at 2am. Someone else "
        "changed it back.\n\n"
        "There are now seventy-one messages, mostly full stops. The name war "
        "has begun."
    ),
    "options": [
        {
            "label": "Propose a democratic vote",
            "description": "Order and fairness.",
            "critical_success": "The vote is clean and the winning name is 'The Bin Collective'. Everyone loves it and it sticks for years.",
            "success": "The vote runs smoothly. The new name is a decent compromise and the flat is calmer.",
            "mild_success": "It ends in a tie and you flip a coin. Someone complains but moves on.",
            "mild_failure": "Three people vote twice and one votes for a spoon emoji.",
            "failure": "The vote is a disaster. The chat splits into two chats with different names.",
            "critical_failure": "Everyone leaves the chat out of boredom. You are alone with a poll that has no votes.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+S", "stress": "-S"},
        },
        {
            "label": "Name it something chaotic",
            "description": "Embrace the chaos.",
            "critical_success": "You rename it 'Damp Cathedral' and the flat adopts it with joy. Visitors say it is a good name.",
            "success": "Your name gets laughs and likes. It is a minor triumph.",
            "mild_success": "A couple of flatmates roll their eyes but leave it.",
            "mild_failure": "Someone changes it back within a minute. A war starts up again.",
            "failure": "You name it after a flatmate's ex by mistake. The chat goes quiet.",
            "critical_failure": "The new name is seen by the warden, who is also in the chat. You get a very long email.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "experiences": [
                            "travelled",
                        ],
                    },
                    "success": "You name it after a bus station you once slept in. It comes with a story, and the flat makes you tell it twice.",
                    "mild_success": "You name it after somewhere you went travelling. Nobody can pronounce it, but they try.",
                    "failure": "You name it a word you picked up abroad. A flatmate looks it up. The chat goes quiet.",
                },
            ],
        },
        {
            "label": "Mute the chat for a week",
            "description": "Peace at last.",
            "critical_success": "Silence is golden. When you return the flat has resolved it with no help and the name is perfectly sensible.",
            "success": "A full week of peace. Your phone battery lasts longer than ever.",
            "mild_success": "You miss a few messages but nothing important.",
            "mild_failure": "You miss the invite to the pizza night, which was posted at the bottom of the chat.",
            "failure": "You discover that an important message about the boiler was buried among the full stops.",
            "critical_failure": "You miss that you were meant to be home for a delivery. The parcel is gone and so is your patience.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "social": "-XS"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Print the name on a mug",
            "description": "Make it real.",
            "critical_success": "The mug is a hit. The whole flat orders one, and the print shop gives you a discount for becoming a regular.",
            "success": "The mug is cute and the flat adopts it. People are fond of it.",
            "mild_success": "The mug arrives with a typo, but the typo is funnier.",
            "mild_failure": "The mug takes three weeks to arrive and by then the name has changed.",
            "failure": "The mug is of poor quality. The name fades after the first wash.",
            "critical_failure": "The mug turns up with the wrong flat's name, and a stranger on the other side of town gets yours.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-XS", "happiness": "+S"},
        },
    ],
}
