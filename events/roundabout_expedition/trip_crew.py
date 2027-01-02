# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   trip_nobody_has_seen_the_middle [roundabout_expedition/nobody_has_seen_the_middle.py]: any option except leave_it_alone (next day)
# Always books:
#   trip_supplies [roundabout_expedition/trip_supplies.py]: any option (next day)
# --- End of story links ---

# Roundabout expedition, part two: one companion, if they say yes
# (trip_with_ flags; trip_company for any of them). Leads to
# trip_supplies.

EVENT = {
    "id": "trip_crew",
    "title": "Who's Coming With You?",
    "description": "The rules of exploration are clear. Somebody to carry things, somebody to ask 'are we nearly there', and somebody to blame.\n\nYou have the budget for one person.",
    "followup_only": True,
    "faction": None,
    "after": [
        {
            "event": "trip_nobody_has_seen_the_middle",
            "option": "sign_up_as_leader",
        },
        {
            "event": "trip_nobody_has_seen_the_middle",
            "option": "go_but_ask_for_expenses",
        },
        {
            "event": "trip_nobody_has_seen_the_middle",
            "option": "look_at_it_from_a_bridge_first",
        },
    ],
    "options": [
        {
            "label": "Ask Big Sue",
            "description": "She can mend almost anything.",
            "conditions": {
                "cast": {
                    "fixer": "met",
                },
            },
            "critical_success": "Big Sue has already built a folding bridge 'in case anyone ever asked'. You have a crew.",
            "success": "Big Sue is at the door before you've finished asking. She's brought a winch. You have a crew.",
            "mild_success": "Big Sue says yes, if she can bring the big bag. You have a crew.",
            "mild_failure": "Big Sue would love to, but she's promised a washing machine. You're on your own.",
            "failure": "Big Sue is halfway inside a boiler and may be some time. You're on your own.",
            "critical_failure": "Big Sue says she mended that roundabout once, and won't say what was wrong with it. She isn't going back.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "trip_with_sue",
                    "trip_company",
                ],
            },
        },
        {
            "label": "Ask Mr Pemberton",
            "description": "He owns binoculars, and has notes on hedges.",
            "conditions": {
                "cast": {
                    "neighbour": "met",
                },
            },
            "critical_success": "Mr Pemberton has a hand-drawn map of the first thirty metres. He's never told a soul. You have a crew.",
            "success": "Mr Pemberton arrives dressed all in hedge colours. It takes you a while to find him. You have a crew.",
            "mild_success": "Mr Pemberton agrees, so that he can write it all down. He's brought his notebook. You have a crew.",
            "mild_failure": "Mr Pemberton will come as far as the kerb. You're on your own after that, but he'll write it all down.",
            "failure": "Mr Pemberton can't leave the street unobserved. Not on a Thursday. You're on your own.",
            "critical_failure": "Mr Pemberton says he's been watching that roundabout for years, and that it has recently started watching him. He bolts the door.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "trip_with_pemberton",
                    "trip_company",
                ],
            },
        },
        {
            "label": "Ask Bernadette",
            "key": "ask_bernadette",
            "description": "Seventy-one, and once carried a piano for fun.",
            "conditions": {
                "cast": {
                    "lifter": "met",
                },
                "flags": [
                    "item_gym",
                ],
            },
            "critical_success": "Bernadette turns up with a rucksack on each arm and a cake in the shape of a roundabout. You have a crew.",
            "success": "Bernadette picks up the bags, then you, then puts you down again. You have a crew.",
            "mild_success": "Bernadette says she'll come if she can carry something. You have a crew.",
            "mild_failure": "Bernadette has an exercise bike class. She cries a bit. You're on your own.",
            "failure": "Bernadette is heartbroken, pet, but it's the day she trains her legs at the gym. You're on your own.",
            "critical_failure": "Bernadette hugs you goodbye in case she doesn't see you again. Then she goes to train her legs. You can't feel your ribs, and you're on your own.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+S",
                "fitness": "+S",
            },
            "failure_effects": {
                "stress": 15,
            },
            "sets": {
                "flags": [
                    "trip_with_bernadette",
                    "trip_company",
                ],
            },
        },
        {
            "label": "Ask Gerald",
            "description": "He's small, he's scheming and he's never got lost.",
            "conditions": {
                "cast": {
                    "hamster": "met",
                },
            },
            "critical_success": "Gerald unrolls a plan of the roundabout's drains. You'd always wondered what he did at night. You have a crew.",
            "success": "Gerald is already packed. The rucksack is the size of a walnut. You have a crew.",
            "mild_success": "Gerald climbs into your top pocket without a word. You have a crew.",
            "mild_failure": "Gerald would want paying in advance, and in seeds. You're on your own.",
            "failure": "Gerald has other business. You don't ask. You're on your own.",
            "critical_failure": "Gerald looks at the map, looks at you and slowly eats the map. You're on your own.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "trip_with_gerald",
                    "trip_company",
                ],
            },
        },
        {
            "label": "Put up a card",
            "description": "'Wanted: somebody to come with me. Bring your own sandwiches.'",
            "critical_success": "A woman called Pat answers. She's crossed every road in the county, and this is the last one. You have a crew.",
            "success": "A woman called Pat answers. She used to help children cross the road outside a school, and traffic is afraid of her. You have a crew.",
            "mild_success": "A woman called Pat answers. She doesn't say much. She's brought sandwiches. You have a crew.",
            "mild_failure": "A man rings, breathes for a bit and says he's changed his mind. You're on your own.",
            "failure": "Nobody rings. One person rings to say that they won't be ringing. You're on your own.",
            "critical_failure": "Forty people come to the interview. None of them is there about the roundabout. You're on your own, and out of biscuits.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "stress": 15,
            },
            "sets": {
                "flags": [
                    "trip_with_stranger",
                    "trip_company",
                ],
            },
        },
        {
            "label": "Go alone",
            "description": "Nobody to blame. Nobody to share with.",
            "critical_success": "You stand at the window with your hands on your hips. You look like somebody who will get a statue one day.",
            "success": "You feel light. You hum while you pack.",
            "mild_success": "Just you, then. You've always got on well with yourself.",
            "mild_failure": "You're fine about it. You tell the kettle that you're fine about it.",
            "failure": "You talk yourself through the plan. You have some objections.",
            "critical_failure": "You announce it so bravely in the café that nobody dares offer. You were rather hoping that they would.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "stress": "-S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "trip_high_spirits",
                ],
            },
        },
    ],
}
