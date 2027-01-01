# A Flat of Your Own
# Living with flatmates, a place of your own comes up. Cheaper ways in
# than moving straight out of your parents' house.

EVENT = {
    "id": "home_flat_of_your_own",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"living": "shared"},
    "weight": 7,
    "title": "A Flat of Your Own",
    "description": (
        "Your flatmate keeps a lizard in the bath. It's called Derek, and it "
        "watches you brush your teeth, every time. On the noticeboard at "
        "the corner shop, three cards catch your eye: a tiny flat to rent, a "
        "council housing draw, and a lady who needs someone to mind her house "
        '"for a while".\n\n'
        "Derek blinks, one eye at a time. It's time."
    ),
    "options": [
        {
            "label": "Rent the tiny flat",
            "description": "One room, one window, all yours.",
            "critical_success": "The tiny flat turns out to have a roof terrace nobody mentioned. You sit up there with a cup of tea and feel like a king.",
            "success": "It's small, but there's no lizard. You do a little dance in the middle of the floor, carefully, because there isn't much floor.",
            "mild_success": "The flat is so small the bed folds into the wall, and occasionally with you in it. Still yours.",
            "mild_failure": "Someone else signs for it the morning you go to look. You stay with Derek.",
            "failure": "The flat was a cupboard with a curtain. You walk away. Derek is waiting.",
            "critical_failure": "You pay the deposit, and everything else you have, to a man in the street who isn't the landlord. He isn't anything. He's gone.",
            "critical_failure_effects": {"money": "=0", "stress": 30},
            "checks": {"money": 1, "social": 1},
            "effects": {"happiness": "+M", "money": "-M", "stress": "+XS"},
            "failure_effects": {"stress": "+S"},
            "sets": {"living": "own_place"},
        },
        {
            "label": "Enter the council housing draw",
            "description": "Free to enter. Long odds.",
            "critical_success": "Your name comes out first. A sunny flat with a balcony and a lovely neighbour who waters your plants when you're away.",
            "success": "Your number comes up! A plain little flat with a working boiler. Luxury.",
            "mild_success": "You get a flat on the fourteenth floor. The lift is broken, but it's yours, and your legs will be magnificent.",
            "mild_failure": "You're number 412 on the list. They'll write.",
            "failure": "They lose your form. Twice. You stay with Derek.",
            "critical_failure": "They give your flat to someone with the same name as you. They send you their bins.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": 15},
            "sets": {"living": "own_place"},
        },
        {
            "label": "Mind the lady's house",
            "description": '"For a while" could mean anything.',
            "critical_success": "The lady moves to Spain, sends you a postcard and tells you to keep the place. You water her geraniums forever.",
            "success": "She's away for a long, long time. The house is yours in every way except on paper, and nobody's checking the paper.",
            "mild_success": "You move in. The house comes with seven cats and a parrot who repeats everything you say. It's still yours.",
            "mild_failure": "She's back after a week. 'That's enough of a while,' she says. You go back to Derek.",
            "failure": "The house is haunted. Politely, but firmly. You leave after one night.",
            "critical_failure": "It wasn't her house. It's an extremely long conversation with the police, and you don't come out of it the same.",
            "critical_failure_effects": {"stress": "=100"},
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "stress": "-XS"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"living": "own_place"},
        },
        {
            "label": "Make peace with Derek",
            "description": "He's not a bad lizard, really.",
            "critical_success": "You and Derek become best friends. He sits on your shoulder while you cook. The flatshare has never been happier.",
            "success": "You buy Derek a little hat. He doesn't hiss once. Home is home.",
            "mild_success": "Derek tolerates you. You tolerate Derek. Nobody uses the bath.",
            "mild_failure": "Derek hisses at every offer. You shower at the gym now.",
            "failure": "Derek bites your toe. Your flatmate takes Derek's side.",
            "critical_failure": "Derek has babies. Derek is apparently Doris. There are now nine lizards in the bath.",
            "critical_success_sets": {"flags": ["best_friend"], "friend_name": "Derek"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "You and Derek are thick as thieves. He sits on your shoulder while you cook. The flatshare has never been happier.",
                }
            ],
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "social": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
