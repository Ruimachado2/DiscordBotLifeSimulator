# Hunters at the Door

EVENT = {
    "id": "vamp_hunters_door",
    "forms": ["vampire"],
    "weight": 1.5,
    "weight_grows": 0.5,
    "no_tokens": True,
    "title": "Hunters at the Door",
    "description": (
        "Three people in long leather coats are standing on your doorstep. "
        "One has a crossbow. One has a bag of garlic. One has a "
        "clipboard.\n\n"
        "'Evening,' says the one with the clipboard. 'We're from the "
        "Vampire Hunters' Guild. Got a minute?'"
    ),
    "options": [
        {
            "label": "Pretend you're selling double glazing",
            "conduct": "shifty",
            "description": "Nobody suspects a salesperson.",
            "critical_success": "Your pitch is so good the hunters order triple glazing for their headquarters. They leave delighted, with a brochure and no idea who you are.",
            "success": "You talk about window frames for so long that the hunters flee. They won't be back down this street for a good long while.",
            "mild_success": "The hunters leave, but they've booked a home visit for a quote next Thursday. You'll need to find some double glazing.",
            "mild_failure": "They're not fooled, but they're not sure either. The one with the crossbow fires a warning bolt through your letterbox and they leave to 'check something'.",
            "failure": "They see right through it. You don't have a reflection in your own window.",
            "critical_failure": "You proudly show them a window as a sample. It reflects three hunters reaching for their stakes, and not you. You slam the door just in time, minus a sleeve.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"health": "-S", "stress": "-M"},
            "failure_effects": {"health": "-L", "stress": "+M"},
        },
        {
            "label": "Turn into a bat and fly away",
            "description": "Flap for your life.",
            "critical_success": "You flap off in a perfect arc, loop the church spire and land on the hunters' van, which you follow home. Now you know where they live.",
            "success": "You flap off into the night. The hunter with the crossbow misses, then hits the clipboard guy in the hat.",
            "mild_success": "You get away, but you fly into a washing line and spend the night tangled in a stranger's pyjamas, waiting until it's safe.",
            "mild_failure": "You fly, but low and wobbly. A crossbow bolt clips your wing and you limp into a hedge until they give up.",
            "failure": "You turn into a bat but forget how to fly. You hop away very slowly. They follow at a walking pace.",
            "critical_failure": "You fly straight into the bag of garlic. You only just escape, a bit burnt, bald on one wing and smelling like a pizza shop.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"health": "-S", "happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": -30},
            "deadly": "Staked on their own doorstep by the Vampire Hunters' Guild, mid-flap",
        },
        {
            "label": "Invite them in for tea",
            "description": "Keep your friends close and your hunters closer.",
            "critical_success": "The tea goes so well that the Guild hires you as a consultant. You get a badge, a pension and their full hunting schedule.",
            "success": "Over tea and biscuits, they realise you're quite nice. They cross you off the list. For now.",
            "mild_success": "They cross you off the list, but only after eating all your biscuits and staying until 4am telling hunting stories.",
            "mild_failure": "One of them spots your coffin through the kitchen door. You claim it's a very long bread bin. They leave, but they write down 'long bread bin'.",
            "failure": "The tea is a trap. Theirs, not yours. There was garlic in the biscuits.",
            "critical_failure": "They spike your tea with holy water. You spit it at the ceiling, stagger into the garden and spend three nights recovering in the compost heap.",
            "text_variants": [
                {
                    "conditions": {"flags": ["was_zombie"]},
                    "success": "Over tea they learn you've been undead twice. The clipboard has no box for that, so they cross you off. For now.",
                    "critical_success": "You swap zombie stories until dawn. The Guild makes you an honorary consultant and takes the crossbow home unfired.",
                    "failure": "The tea is a trap. Theirs, not yours. 'We had you down as repeat business,' says the clipboard.",
                },
            ],
            "checks": {"social": 1},
            "effects": {"health": "-S", "social": "+M", "stress": "-S"},
            "failure_effects": {"health": -30, "happiness": "-M"},
            "deadly": "Killed with a wooden stake on their own doorstep by vampire hunters, while trying to fly away",
        },
        {
            "label": "Move to another country",
            "description": "Pack the coffin. Book a night flight.",
            "critical_success": "You move to a foggy town where everyone sleeps all day anyway. The hunters lose your trail, you get homesick, and the neighbours welcome you back with soup.",
            "success": "You start a new life somewhere foggy and miss your own bins within days. By the time you're home the hunters have lost your trail. It costs a fortune.",
            "mild_success": "You get away, but the only flight lands at noon. You spend your only day in the new country hiding in a luggage trolley, then fly home.",
            "mild_failure": "The hunters don't follow, but your coffin goes to the wrong country. You give up, go home and sleep in a wardrobe while it's posted back.",
            "failure": "They're on the same flight. Two rows behind. They wave.",
            "critical_failure": "You arrive, unpack and find the hunters have moved in next door. They've brought a welcome basket. It's garlic. You're home by the next night.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"money": "-L", "stress": "-S"},
            "failure_effects": {"health": "-M", "stress": "+M"},
        },
        {
            "label": "Say you're seeing Morwenna",
            "description": "Say her name. Carefully.",
            "conditions": {
                "happened": [
                    {
                        "event": "vamp_morwenna_calls",
                        "option": "cook_her_dinner_at_yours",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "The crossbow man goes pale, apologises and leaves the garlic with the neighbour. Nobody crosses Morwenna.",
            "success": "'Morwenna's one?' They put you down as 'already taken' and go.",
            "mild_success": "They ring her to check. She takes a long time to answer, on purpose.",
            "mild_failure": "Morwenna turns out to owe the clipboard man a fiver. He wants it from you.",
            "failure": "'She said that about the last one,' says the clipboard, and shows you the last one's entry.",
            "critical_failure": "Morwenna is in the van. You had forgotten her birthday. She lets them in.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": "-M", "stress": "+M"},
        },
        {
            "label": "Refer them to Sallow House",
            "key": "member_refer_them_to_sallow_house",
            "description": "You're Of the Household. There's a procedure.",
            "conditions": {"flags": ["member_vampires"]},
            "critical_success": "Lady Sallow writes them one line. They bow to your front door and take you off their list in ink.",
            "success": "The clipboard reads the household's card, sighs and says they don't do Sallow people.",
            "mild_success": "They agree to take it up with her ladyship, and leave to draw lots for who has to.",
            "mild_failure": "Sallow House doesn't answer before dusk. You make small talk through the letterbox until then.",
            "failure": "'Sallow?' says the one with the crossbow. 'They've still got our hat.'",
            "critical_failure": "They follow you to Sallow House, and Mr Hobday has to see everyone off with a warming pan. It's a long, sore night.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_effects": {"health": "-M", "stress": "+M"},
        },
    ],
}
