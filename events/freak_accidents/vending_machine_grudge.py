# A vending machine refuses to give up your crisps, and won't back down.

EVENT = {
    "id": "freak_vending_machine_grudge",
    "title": "The Vending Machine Has Decided",
    "description": (
        "You've put in your money. The crisps have moved forward, stopped, and are now "
        "dangling from the spiral by one corner, held there with what can only be described "
        "as spite. The machine hums smugly. It weighs about half a tonne.\n\n"
        "A little screen flickers: 'NO.'"
    ),
    "options": [
        {
            "label": "Rock the machine",
            "description": "A little shake never hurt anyone. Probably.",
            "critical_success": "One shove and everything falls out: your crisps, three chocolate bars and a can of something discontinued in 1998.",
            "success": "A good rock and the crisps drop. The machine sulks. You win.",
            "mild_success": "The crisps drop after a lot of rocking. You've pulled something in your back.",
            "mild_failure": "The machine rocks back. It lands on your foot and stays there for a while.",
            "failure": "The machine tips forward and pins you to the lino until the caretaker comes.",
            "critical_failure": "The machine leans in very slowly, as if it's been waiting for this its whole life.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": -30},
            "deadly": "Crushed by a vending machine over a packet of crisps",
            "sets": {"rep": {"appliances": "-1"}},
        },
        {
            "label": "Reach up inside it",
            "description": "Your arm will fit. Probably.",
            "critical_success": "You fish out the crisps and find a long-lost watch up there too. Lovely.",
            "success": "A bit of wriggling and the crisps are yours. Your arm is free too, which is nice.",
            "mild_success": "You get the crisps, and your arm, eventually. The fire brigade only had to give advice.",
            "mild_failure": "Your arm gets stuck. You spend the afternoon there, being stared at.",
            "failure": "The flap snaps shut on your arm. It takes three people and a tub of butter to free you.",
            "critical_failure": "The machine starts its restocking cycle with your arm still inside.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": "-L", "social": "-S"},
            "deadly": "Lost an arm-wrestle with a vending machine",
        },
        {
            "label": "Write it a strongly worded letter",
            "description": "Machines respond to paperwork.",
            "critical_success": "The machine reads your letter and, with a small ashamed click, drops the crisps and a refund.",
            "success": "You post the letter through the coin slot. Shortly after, your crisps fall out. Bureaucracy works.",
            "mild_success": "The machine doesn't respond, but writing it has made you feel much better.",
            "mild_failure": "The machine eats the letter and asks for 50p more.",
            "failure": "The machine prints out a reply. It's ruder than yours.",
            "critical_failure": "The machine has reported you to the building manager for harassment.",
            "critical_failure_effects": {"stress": 35},
            "text_variants": [
                {
                    "conditions": {"rep": {"appliances": {"min": 3}}},
                    "success": "The machine recognises a friend of the appliances. Your crisps fall out, with a second packet.",
                    "failure": "It prints a reply saying it expected better from you, of all people.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "bus_ticket_machine_sulk",
                                "option": "ask_how_it_is",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You add 'and how are you?' at the bottom. Shortly after, your crisps fall out.",
                    "mild_success": "The machine has heard you're a good listener and talks for an hour. You feel much better anyway.",
                },
            ],
            "checks": {"intelligence": 1},
            "money_lost": {"mild_failure": "-XS"},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"appliances": "+1"}},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Walk away with dignity",
            "description": "It can keep its crisps. You have your pride.",
            "critical_success": "As you leave, the machine panics and drops everything it has. You don't look back. Legend.",
            "success": "You walk away. It's only crisps. You feel strangely powerful.",
            "mild_success": "You walk away. You'll think about those crisps for a week, but you walk away.",
            "mild_failure": "You walk away, and hear the crisps drop for the next person. You can't go back now.",
            "failure": "You walk away and slip on someone else's dropped crisps.",
            "critical_failure": "The machine plays a mocking little tune as you go. Everyone in the corridor hears it.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "bus_ticket_machine_sulk",
                                "option": "give_it_a_firm_thump",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "success": "You've learnt your lesson from the ticket machine. You walk away, and feel strangely powerful.",
                    "failure": "The ticket machine has sent word. You walk away and slip on someone else's dropped crisps.",
                },
            ],
        },
    ],
}
