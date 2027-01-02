# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   celeb_sir_waffles_sends [celebrity_encounters/sir_waffles_sends.py]: give_him_back_politely on a win (in 6 to 15 days)
# --- End of story links ---

# Sir Waffles Has Chosen You

EVENT = {
    "id": "celeb_famous_dog",
    "title": "Sir Waffles Has Chosen You",
    "description": (
        "Sir Waffles, a sausage dog with nine million followers, his own clothes brand and more friends than you, has escaped his lead in the park and sat on your feet.\n\nHe refuses to move. His team of four assistants is running over. One of them is already writing a statement for the newspapers."
    ),
    "stages": ["teen", "young_adult", "adult"],
    # Not once he has moved in.
    "conditions": {
        "not_happened": [
            {
                "event": "celeb_famous_dog",
                "option": "try_to_steal_him",
                "outcome": "critical_success",
            }
        ]
    },
    "options": [
        {
            "label": "Pose for a photo with him",
            "description": "He has a good side. So do you, probably.",
            "critical_success": "The photo becomes the most liked picture of the year. You're offered a modelling contract, as 'the human in the background'.",
            "success": "Sir Waffles posts it with the words 'my new bestie' (best friend). Your phone doesn't stop buzzing for a week.",
            "mild_success": "You blink in the photo, but Sir Waffles looks so good that nobody cares.",
            "mild_failure": "You're cut out of the photo completely. The words under it say 'me and a bench'.",
            "failure": "Sir Waffles sneezes on you just as the photo is taken. Everyone online shares it as a joke. You're 'Sneeze Person'.",
            "critical_failure": "The photo shows you yawning next to a dog in a smart suit. His nine million followers vote you the worst human in photos.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"flags": ["mood_viral"]},
            "failure_sets": {"flags": ["mood_humiliated"]},
            "text_variants": [
                {
                    "conditions": {"pets": {"min": 1}},
                    "success": "Sir Waffles smells {pet} on your trousers and is delighted. 'My new bestie,' says the caption. {pet} is not speaking to you.",
                    "failure": "Sir Waffles smells {pet} on your trousers and sneezes on you at the exact moment of the photo. You're 'Sneeze Person'.",
                },
            ],
        },
        {
            "label": "Negotiate as his new agent",
            "description": "He clearly wants a new manager.",
            "critical_success": "You get him a film, three adverts and a deal with a biscuit company. Your ten per cent is huge and he licks your face.",
            "success": "You get Sir Waffles a dog food deal. His old team is furious, but the cheque clears.",
            "mild_success": "You get him a small deal with a local pet shop. He's paid in sausages; you're paid in a voucher.",
            "mild_failure": "His old team sends you a legal warning to stop, written on a dog bone.",
            "failure": "Sir Waffles fires you in a short video that's just him turning his back on you. Brutal.",
            "critical_failure": "You accidentally sign him to a ten-year deal advertising a cat litter brand. The internet will never forgive you.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+M", "intelligence": "+S", "stress": "+S"},
        },
        {
            "label": "Try to steal him",
            "conduct": "shifty",
            "description": "He's sitting on your feet. Technically he stole you.",
            "critical_success": "He jumps into your bag willingly. Then he tells his followers (somehow) that he's 'living my best life'. Nobody presses charges, and Sir Waffles moves in.",
            "success": "You get to the bus stop before they catch you. Sir Waffles looks proud of you.",
            "mild_success": "You make it as far as the ice cream van. It was a lovely ninety seconds.",
            "mild_failure": "His assistants rugby-tackle you into a flowerbed. Sir Waffles films it, somehow.",
            "failure": "His security team includes two retired police dogs. You spend the night in a holding cell that smells of biscuits.",
            "critical_failure": "Forty people film you stealing him. You're on the evening news as 'the Sausage Snatcher' (a dog thief). Your mum has seen it.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L"},
            "failure_effects": {"money": "-M", "stress": 20},
            "failure_sets": {"flags": ["mood_humiliated"]},
            "critical_success_sets": {"pets": "+1"},
        },
        {
            "label": "Give him back politely",
            "conduct": "kind",
            "description": "Good dogs go home.",
            "critical_success": "His owner is so grateful that you're invited to Sir Waffles's birthday party, which has a chocolate fountain and a minor royal.",
            "success": "The team thanks you and gives you a signed paw print. It's surprisingly moving.",
            "mild_success": "They say 'cheers' and run off. Sir Waffles looks back at you sadly.",
            "mild_failure": "Sir Waffles growls at you the whole way back. His followers decide you're a dog-napper.",
            "failure": "His team says they will take you to court, because he now cries when he walks past your bench.",
            "critical_failure": "Sir Waffles starts appearing outside your house every night, howling. His fans set up a camp on your lawn.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
    ],
}
