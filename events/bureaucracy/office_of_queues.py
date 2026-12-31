# The Office of Queues

EVENT = {
    "id": "admin_office_of_queues",
    "title": "The Office of Queues",
    "description": (
        "You've been sent to the Office of Queues to get a ticket for the "
        "queue. The queue for the ticket goes round the building, across "
        "the car park and into the next town.\n\n"
        "The man in front of you has been queueing since 1987. He has a "
        "tent, a kettle and a beard he's named Geoffrey."
    ),
    "stages": ["teen", "young_adult", "adult"],
    "options": [
        {
            "label": "Queue properly, like a citizen",
            "description": "It's the British thing to do.",
            "critical_success": "The queue suddenly moves at incredible speed and you're served in ten minutes. The man with the tent weeps with joy and gives you Geoffrey's blessing.",
            "success": "After a long, oddly pleasant day of chatting to strangers, you get your ticket. You've made three friends and learned to play cribbage.",
            "mild_success": "You get a ticket, but it's for the queue for the queue. Progress, of a sort.",
            "mild_failure": "You reach the front just as the window closes for lunch. Lunch lasts three days.",
            "failure": "You fall asleep and wake up at the back. Someone has drawn a moustache on you.",
            "critical_failure": "The queue absorbs you. You're given a tent and a number. Your mum visits on Sundays.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "happiness": "+S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sport_queueing_championship",
                                "option": "enter_the_main_queue",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You queue with championship posture. The man with the tent recognises the technique and waves you ahead.",
                    "failure": "You've competed in this, and you still fall asleep. Somebody draws a moustache on a former championship competitor.",
                    "mild_success": "Your tutting gets you a polite nod and, eventually, a ticket.",
                },
            ],
        },
        {
            "label": "Queue-jump through the roof",
            "description": "Down the air vent, straight to the counter.",
            "critical_success": "You drop from the ceiling onto the counter in a perfect three-point landing. The clerk is so impressed he serves you first and gives you a lollipop.",
            "success": "You crawl through the vents and pop out next to the counter. Nobody can prove anything.",
            "mild_success": "You come out one window too far and have to queue behind just two people.",
            "mild_failure": "You get stuck in the vent for an hour. People in the queue below can hear you apologising.",
            "failure": "The ceiling tile gives way. You land on the queue. The queue does not forgive you.",
            "critical_failure": "You crash through three floors of ceiling and land in the archive basement under a filing cabinet.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": "-XL"},
            "failure_sets": {"rep": {"council": "-1"}},
            "deadly": "Fell through the ceiling of the Office of Queues while queue-jumping",
        },
        {
            "label": "Start a rival, faster queue",
            "description": "Competition drives efficiency.",
            "critical_success": "Your queue moves so fast the council hires you to run the whole office. Geoffrey's owner is finally served.",
            "success": "Hundreds join your queue. It leads to an ice cream van, but people are happy.",
            "mild_success": "A few people join your queue. It goes nowhere, but they enjoy the company.",
            "mild_failure": "Nobody joins. You stand alone, being a queue of one, looking silly.",
            "failure": "The council fines you for running an unlicensed queue. You must queue to pay it.",
            "critical_failure": "The two queues collide and a terrible queue war begins. It's mentioned in the national news. You're named.",
            "checks": {"social": 1, "intelligence": 1},
            "money_lost": {"failure": "-S"},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Go home and pretend you never needed it",
            "description": "Whatever it was for can't be that important.",
            "critical_success": "It turns out the ticket was never needed. The law changed while you were walking home. Smug for a week.",
            "success": "You go home and have a nice cup of tea. Nothing bad happens. Yet.",
            "mild_success": "You go home, though you worry about it for the rest of the evening.",
            "mild_failure": "A letter arrives the next day reminding you that you need the ticket. It's in red.",
            "failure": "The ticket was for your bin collection. Your bins are not emptied for a month.",
            "critical_failure": "The ticket was needed to prove you exist. The council quietly stops believing in you.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
        },
        {
            "label": "Send your office ghost up the queue",
            "description": "You're on the books. Rattle something.",
            "critical_success": "Your chains clear a path from here to the counter. Even the man with the tent steps aside. You're served before the clerk has finished screaming, and he thanks you for the visit.",
            "success": "A few tasteful moans and the queue lets a colleague through. Professional courtesy: you're out in ten minutes.",
            "mild_success": "You rattle half-heartedly. Some people move.",
            "mild_failure": "The man with the tent has been haunted before. He is not impressed and nor is anyone behind him.",
            "failure": "The Office has its own ghost, and you're on its patch. You're escorted to the back.",
            "critical_failure": "Your own supervisor from Records is in the queue. Moonlighting. There's a form, and a docked fee.",
            "conditions": {"flags": ["office_ghost"]},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Go in by the staff door",
            "key": "member_use_the_staff_door",
            "description": "Your lanyard has places to be.",
            "critical_success": "You're through, served and back out with a custard slice before Geoffrey's owner has blinked. You bring him one too.",
            "success": "The staff door swings open and there's your ticket on the side. Lovely.",
            "mild_success": "You get in, but have to help with the washing up before anybody'll serve you.",
            "mild_failure": "The door code changed on Monday. You press buttons in front of the whole queue.",
            "failure": "Somebody spots you and gives you a shift on the window. The queue is all yours now.",
            "critical_failure": "The man with the tent sees you sneak in. The queue turns as one, and it remembers.",
            "conditions": {
                "flags": ["member_council"],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "standing": {
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
        },
    ],
}
