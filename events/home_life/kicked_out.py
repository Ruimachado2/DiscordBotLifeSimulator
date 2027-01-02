# The Last Straw
# A rare teen event: get kicked out and start paying rent early.

EVENT = {
    "id": "home_kicked_out",
    "stages": ["teen"],
    "conditions": {"living": "parents"},
    "weight": 0.4,
    "once": True,
    "title": "Your Parents Have Had Enough",
    "description": (
        "It started with the blue cat. Then the chemistry set in the "
        "bath. Today, the fire brigade returned your mum's car from the "
        "top of a bus shelter.\n\n"
        'Your parents sit you down. "We love you," they say, "but '
        'you need to pack a bag."'
    ),
    "options": [
        {
            "label": "Beg for one last chance",
            "text_variants": [
                {
                    "conditions": {
                        "cast": {
                            "mentor": "met",
                        },
                    },
                    "success": "{mentor} happens to call and vouches for you, mysteriously. You can stay, on probation.",
                },
            ],
            "description": "Cry. Promise everything. Cry more.",
            "critical_success": "Your speech is so moving that your parents cancel the eviction, apologise for doubting you and dye the cat back to its normal colour.",
            "success": "Your tearful speech is so moving that your dad cries too. You can stay, on probation.",
            "mild_success": "You can stay, on strict probation: in bed by nine, no chemistry, and the blue cat gets your room. You sleep in the box room.",
            "mild_failure": "Your parents almost crack, then the smoke alarm goes off for no reason. That's the final sign. You pack a bag and move into a friend's spare room.",
            "failure": "Halfway through your speech, the cat walks in. It is still blue. You're out.",
            "critical_failure": "You cry so hard you flood the kitchen. The blue cat swims past. Your parents drive you to a flatshare personally and wave you off with real enthusiasm.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"happiness": "-M", "stress": 20},
            "failure_sets": {"living": "shared"},
        },
        {
            "label": "Move in with a friend",
            "description": "Their parents are probably more relaxed.",
            "critical_success": "Your friend's family treat you like royalty. Their gran teaches you poker, soup and how to do well in life, in that order.",
            "success": "Your friend's family takes you in. Their gran teaches you poker and how to make soup.",
            "mild_success": "Your friend's family takes you in, but you share a bunk bed with your friend and their very loud snoring.",
            "mild_failure": "You move in, but their parents insist on family karaoke every night. You must perform. There is a points table.",
            "failure": "Their parents are not chill. You have a curfew of 7 p.m. and must pay rent in chores and coins.",
            "critical_failure": "Their parents are stricter than yours, the gran cheats at poker and you pay rent in coins from down the sofa. You also have to wear a bell.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S", "stress": "+S"},
            "sets": {"living": "shared"},
            "failure_sets": {"living": "shared"},
            "money_lost": {"critical_failure": "-XS", "failure": "-XS"},
        },
        {
            "label": "Get a job and pay rent",
            "key": "get_a_job_and_pay_board",
            "conditions": {"flags": ["-has_job"]},
            "description": "Offer your parents rent to stay.",
            "critical_success": "Your parents are so impressed they let you stay, and the chip shop makes you employee of the month on day one. You smell of vinegar and success.",
            "success": "They're so impressed by your maturity that they let you stay AND get a part-time job at the chip shop.",
            "mild_success": "You can stay and you get the chip shop job, but you're on the fryer and come home smelling of batter every single night.",
            "mild_failure": "You get the chip shop job, but your parents still want you out. They help you move into a flatshare and drop round leftovers once a week.",
            "failure": "They accept your money, then kick you out anyway. You now have a job at the chip shop and a lumpy sofa in a flatshare.",
            "critical_failure": "You get the job, then set the fryer on fire on day one. Somehow you keep it, but your parents have changed the locks before you're home.",
            "checks": {"intelligence": 1, "health": 1},
            "difficulty": "easy",
            "effects": {"money": "+S", "stress": "+S"},
            "sets": {"flags": ["has_job"], "income": 3},
            "failure_sets": {"flags": ["has_job"], "income": 3, "living": "shared"},
        },
        {
            "label": "Build a treehouse in the park",
            "description": "Who needs parents? You have a hammer.",
            "critical_success": "Your treehouse is so magnificent it gets its own postcode. The council lets you keep it, and squirrels queue down the street for tours. You take a room in the flatshare opposite, just for the toilet.",
            "success": "Your treehouse is so impressive the council lets you keep it. You charge squirrels for tours, and sleep in a flatshare over the road, which has a toilet.",
            "mild_success": "The treehouse stands, but it leans. All your soup ends up on one side of the bowl. By Friday you've taken a room in a flatshare, where the floor is level.",
            "mild_failure": "The treehouse half-collapses on day two. A pigeon claims the half that's still up. You move into a flatshare, with splinters.",
            "failure": "The treehouse collapses in the first breeze. You're homeless AND covered in splinters, until a flatshare takes you in and lends you the tweezers.",
            "critical_failure": "The treehouse collapses with you in it, then the tree falls on the treehouse. You crawl out full of splinters, the squirrels take everything, and you end up in the box room of a flatshare.",
            "critical_failure_effects": {"health": -30},
            "checks": {"intelligence": 1, "health": 1},
            "money_lost": {"critical_failure": "-M"},
            "effects": {"happiness": "+L", "stress": "+XS"},
            "failure_effects": {"health": -20, "happiness": "-S"},
            "standing": {"success": {"council": "+1"}, "critical_success": {"council": "+1"}},
            "sets": {"living": "shared"},
            "failure_sets": {"living": "shared"},
        },
    ],
}
