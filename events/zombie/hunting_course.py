# The Weekend Zombie Hunting Course
# Some people from the office are learning to hunt zombies. You're the practice.

EVENT = {
    "id": "zombie_hunting_course",
    "forms": ["zombie"],
    "weight_grows": 0.3,
    "no_tokens": True,
    "title": "The Weekend Zombie Hunting Course",
    "description": (
        "A minibus pulls up outside your house. Twelve office workers in "
        "matching hi-vis vests climb out, holding cricket bats and "
        "clipboards.\n\n"
        "Their instructor, a man called Clive with a whistle, points at "
        "you. 'Right, team. That's a real one. Remember your training.'"
    ),
    "options": [
        {
            "label": "Shuffle away as fast as you can",
            "key": "shamble_away_as_fast_as_you_can",
            "description": "Which is not very fast.",
            "critical_success": "You shuffle into the woods, where the whole course gets lost. They're found two days later, and you're long gone.",
            "success": "You get away. They're very slow too. Office workers, you see.",
            "mild_success": "You get away, minus an ear. One of them takes it home as a souvenir.",
            "mild_failure": "They catch up and hit you with their bats a few times before Clive blows his whistle for lunch.",
            "failure": "They corner you by the recycling bins and practise their swings on you.",
            "critical_failure": "You shuffle straight into the minibus. They drive you to the training centre to show you to the class.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"stress": "-M", "health": "-S"},
            "failure_effects": {"health": -30},
            "deadly": "Taken out by a weekend zombie-hunting course. They all got a certificate",
        },
        {
            "label": "Join in and pretend to be a trainee",
            "description": "Grab a vest. Blend in.",
            "critical_success": "You're top of the class. Clive gives you a certificate and offers you a job as an instructor. Nobody ever suspects.",
            "success": "You spend the day hunting 'zombies' with them and nobody notices. You get a free sandwich.",
            "mild_success": "You blend in, but you keep groaning when you stand up. They think it's your back.",
            "mild_failure": "Your arm falls off during a practice swing. You say it's a prop. They half believe you.",
            "failure": "Clive spots that you don't have a pulse during the first-aid section.",
            "critical_failure": "You're chosen to demonstrate on the 'zombie dummy'. You are the dummy. They don't realise until the end.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-L", "social": "-S"},
            "deadly": "Volunteered for the zombie-hunting course's demonstration. Was the demonstration",
        },
        {
            "label": "Hide in the shed",
            "description": "Lock the door. Breathe quietly. You don't need to breathe.",
            "critical_success": "They search everywhere but the shed. You doze off among the plant pots and wake up to a quiet street.",
            "success": "They give up and go to the pub. You emerge, covered in compost but intact.",
            "mild_success": "They don't find you, but one of them sits on the shed roof eating crisps for an hour.",
            "mild_failure": "They hear you knock over a rake. Clive sends in the work experience lad, who is terrified.",
            "failure": "They find you and lock you in the shed. You spend a week in there with the lawnmower.",
            "critical_failure": "The shed falls down around you when they lean on it. You're found under a deckchair with a trowel through your hat.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": -20},
        },
        {
            "label": "Offer them a tea break",
            "description": "Even hunters need a cup of tea.",
            "critical_success": "Tea and cake turn into a long talk. The whole course decides zombies have feelings and leaves you a thank-you card.",
            "success": "They stop for tea. By the time they've finished, they've forgotten why they came.",
            "mild_success": "They have the tea, then remember why they came, but they're too full of cake to run.",
            "mild_failure": "Clive says 'no breaks until the target is down'. A few of them still take a biscuit.",
            "failure": "They have the tea and bat you anyway. Rude.",
            "critical_failure": "You put sugar in their tea with a hand that falls into the pot. They scream and attack all at once.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "manor_the_letter",
                                "option": "sell_it_unseen",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "It's Clive, who bought Mallowmere from you without seeing it. He's taken up hunting to get out of the house. Over tea he only wants to talk about the butler.",
                    "critical_success": "Clive, the man who bought Mallowmere, is so grateful for a cup of tea with someone who isn't see-through that he sends the whole course home.",
                    "failure": "It's Clive, who bought Mallowmere from you without seeing it. He has the tea and hits you with his bat anyway. 'That's for the spoons,' he says.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"health": -20},
        },
        {
            "label": "Call the Sunday walkers for help",
            "key": "call_the_sunday_ramble_for_backup",
            "description": "Safety in numbers. Slow numbers.",
            "conditions": {"happened": [{"event": "zombie_horde_ramble", "outcome": "win"}]},
            "critical_success": "Forty zombies shuffle round the corner with a whistle. The office workers join the walking group on the spot.",
            "success": "The horde arrives in time for mid-morning tea, and the course is cancelled.",
            "mild_success": "Three zombies turn up. It's enough to cause a long discussion about insurance.",
            "mild_failure": "The horde takes the scenic route and arrives on Tuesday.",
            "failure": "The course counts the horde as an extra lesson. You're all chased round the car park.",
            "critical_failure": "The leader of the walk can't find the address. You're left holding the whistle as the cricket bats come out.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": -20},
        },
    ],
}
