# The Forgotten PE Kit

EVENT = {
    "id": "school_forgotten_pe_kit",
    "stages": ["teen"],
    "title": "The Forgotten PE Kit",
    "description": (
        "Double PE is in ten minutes and your kit is on the radiator at home, steaming gently. "
        "Mr Hobbs, the teacher, has a rule: no kit, no excuses, and a spare outfit from the Lost Box.\n\n"
        "Everyone knows the Lost Box. Nobody knows what is in the bottom of the Lost Box."
    ),
    "options": [
        {
            "label": "Borrow from a friend",
            "description": "Someone will have a spare shirt. Hopefully.",
            "critical_success": "Three friends offer you kit. You wear the best bits of each and look like a sporty magpie. Mr Hobbs gives you a thumbs up.",
            "success": "A friend lends you a spare shirt and shorts. They are slightly too big, but they smell of fabric softener.",
            "mild_success": "You get a shirt and a sock and a whole lot of advice. You are dressed enough for Mr Hobbs.",
            "mild_failure": "The shorts you borrow are from a much smaller friend. You run the lesson quite carefully.",
            "failure": "Your friend's kit has their name in huge letters on the back. You are called by it all day.",
            "critical_failure": "The borrowed shorts belong to someone you've been avoiding. A big, awkward meeting happens on the track.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-XS"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "{friend} always carries a spare, for you specifically. It has been washed and labelled 'WHEN YOU FORGET'.",
                    "mild_success": "{friend} lends you the kit and will be mentioning it for some time.",
                    "failure": "{friend} has forgotten theirs too. You face the Lost Box together, which is something.",
                }
            ],
        },
        {
            "label": "Face the Lost Box",
            "description": "Rummage. Be brave. Don't smell anything.",
            "critical_success": "At the very bottom you find an immaculate vintage kit with a school crest. You look like a retro champion.",
            "success": "You find a decent pair of shorts and a shirt only a little crusty. It could have been much worse.",
            "mild_success": "You find mismatched kit that is mostly clean. Mr Hobbs gives you a nod that says 'brave'.",
            "mild_failure": "You wear a single, very long sock and one shoe. You hop through the warm-up to some applause.",
            "failure": "The Lost Box kit has a mysterious stain. It is, thankfully, jam. Probably.",
            "critical_failure": "You find a name label inside: 'D. HOBBS, 1989'. It's Mr Hobbs's old kit. He asks for it back.",
            "checks": {"health": 1},
            "effects": {"stress": "+S", "happiness": "-XS"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "school_lost_property"}]},
                    "success": "After the lost property cupboard, a box holds no fears. You find a decent kit on the first try.",
                    "mild_success": "A lost sock in there seems to recognise you from the cupboard. You take the shorts and leave.",
                    "failure": "The socks in the box have heard about you from the ones in the cupboard. You get the stained kit.",
                }
            ],
        },
        {
            "label": "Pretend to be injured",
            "conduct": "shifty",
            "description": "A very convincing limp.",
            "critical_success": "Your limp is so perfect that Mr Hobbs gives you the role of lesson referee. You spend an hour with a whistle and a clipboard, in bliss.",
            "success": "You get a seat on the bench and a bag of frozen peas for your invented ankle. Nobody asks questions.",
            "mild_success": "Mr Hobbs raises an eyebrow but lets you sit down. You are given a very long list of cones to count.",
            "mild_failure": "You forget which leg is meant to be hurt and swap halfway through. Mr Hobbs just watches.",
            "failure": "You are sent to the nurse, who gives you ice and an ankle check, and calls your mum for 'a chat'.",
            "critical_failure": "You are so convincing that you are given crutches. You must use them for a week, and the ankle is, annoyingly, fine.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "school_dodgeball_final", "option": "fake_an_injury"}
                        ]
                    },
                    "success": "You limp exactly as you did at the dodgeball final. It's a mature performance. Frozen peas are fetched.",
                    "mild_success": "You get the bench, and a long look from Mr Hobbs, who has spoken to Mr Brackley.",
                    "failure": "Mr Hobbs has heard from Mr Brackley. You're sent to the nurse, who calls your mum.",
                }
            ],
        },
        {
            "label": "Do PE in your uniform",
            "description": "Blazer and all. Maximum commitment.",
            "critical_success": "You run so well in a blazer that a sports coach passing by writes down your name, and the class gives you a slow clap on every lap.",
            "success": "You do the whole lesson in a blazer, sweaty and proud. Mr Hobbs calls it 'a statement'.",
            "mild_success": "It is hot and a bit uncomfortable, but you get through it, mostly in the shade.",
            "mild_failure": "Your tie gets caught in the hurdle. You spend three minutes untangling and pretend it was a plan.",
            "failure": "You overheat in the blazer and have to sit down with a very red face and a cup of squash.",
            "critical_failure": "Your trousers split during a sprint start. You finish the lesson wearing the Lost Box shorts, over the top.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+XS", "happiness": "+S"},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
        },
    ],
}
