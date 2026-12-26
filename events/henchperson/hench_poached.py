# The henchperson (engine/henchperson.py) gets a better offer.

EVENT = {
    "id": "hench_poached",
    "title": "A Villain Is Trying to Poach {hench}",
    "description": (
        "A long black car has been parked outside for an hour. In the back sits "
        "Baroness Gloria Smythe-Pickering, a proper villain with a proper volcano, "
        "and she's offering {hench} dental, a cape and twice the wages.\n\n"
        "{hench} keeps looking at the car, then at you, then at your kettle, which is broken."
    ),
    "conditions": {"flags": ["has_henchperson"]},
    "options": [
        {
            "label": "Make a counter-offer",
            "description": "You can't afford a volcano, but you can afford biscuits. Posh ones.",
            "critical_success": "Your offer is so heartfelt the Baroness applauds from the car and drives off. {hench} stays, and tells everyone their boss outbid a volcano. Much more loyal.",
            "success": "{hench} takes your offer and waves the car away. More loyal, and very pleased with the biscuits.",
            "mild_success": "{hench} stays, though they mention the cape a lot. More loyal.",
            "mild_failure": "{hench} stays, but only because the Baroness's car wouldn't start. Less loyal.",
            "failure": "{hench} takes your money and keeps the Baroness's business card in their wallet. Less loyal.",
            "critical_failure": "{hench} takes your offer to the Baroness, who simply doubles hers again. They stay, but they've worked out what they're worth. Less loyal.",
            "checks": {"social": 1},
            "effects": {"money": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["hench_loyalty_up"]},
            "failure_sets": {"flags": ["hench_loyalty_down"]},
        },
        {
            "label": "Remind them of the good times",
            "description": "The time with the goose. The time with the other goose.",
            "critical_success": "By the second goose story {hench} is in tears. They knock on the car window and say 'I'm with them'. Much more loyal.",
            "success": "{hench} laughs at the goose stories and tells the Baroness no thank you. More loyal.",
            "mild_success": "{hench} remembers the geese fondly and decides to stay. For now. More loyal.",
            "mild_failure": "{hench} remembers the geese differently. Mostly the bites. Less loyal.",
            "failure": "Halfway through the story you realise the good times were all quite bad for {hench}. Less loyal.",
            "critical_failure": "The Baroness overhears the goose stories and offers {hench} danger money on top. Less loyal.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["hench_loyalty_up"]},
            "failure_sets": {"flags": ["hench_loyalty_down"]},
        },
        {
            "label": "Wish them well and let them go",
            "description": "Nobody should be kept from a volcano.",
            "critical_success": "{hench} hugs you, gets in the car, and sends postcards from the volcano for years. You've lost a henchperson and gained a pen pal.",
            "success": "{hench} leaves with a cape over one arm and a tear in their eye. No more wages.",
            "mild_success": "{hench} leaves, then comes back for their mug, then leaves again. No more wages.",
            "mild_failure": "{hench} leaves without saying goodbye. The car splashes you on the way out.",
            "failure": "{hench} leaves and tells the Baroness all your secrets, including your PIN, which is your birthday.",
            "critical_failure": "{hench} leaves, and a week later the Baroness's volcano has your sofa in it. You don't ask how.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "money": "-S"},
            "sets": {"flags": ["-has_henchperson"]},
            "failure_sets": {"flags": ["-has_henchperson"]},
        },
        {
            "text_variants": [
                {
                    "conditions": {"flags": ["elected_councillor"]},
                    "success": "You mention planning permission for her volcano. She drives off very quickly. {hench} is impressed. More loyal.",
                    "failure": "The Baroness has more councillors than you've had hot dinners. Her driver puts you back indoors, and {hench} saw.",
                }
            ],
            "label": "March out and tell the Baroness off",
            "description": "On your own doorstep? In your own street?",
            "critical_success": "The Baroness is so shocked anyone's spoken to her like that that she apologises and leaves. {hench} watched it all from the window, starry-eyed. Much more loyal.",
            "success": "You give the Baroness a piece of your mind and she drives off in a huff. {hench} is impressed. More loyal.",
            "mild_success": "You tell her off, a bit squeakily. She leaves anyway. {hench} is touched. More loyal.",
            "mild_failure": "The Baroness rolls the window up halfway through your speech. {hench} saw. Less loyal.",
            "failure": "The Baroness's driver gently picks you up and puts you back indoors. {hench} saw that too. Less loyal.",
            "critical_failure": "The Baroness laughs, presses a button, and your wheelie bins are fired into the sky. {hench} is very quiet. Less loyal.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["hench_loyalty_up"]},
            "failure_sets": {"flags": ["hench_loyalty_down"]},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
