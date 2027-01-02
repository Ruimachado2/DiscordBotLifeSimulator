# The llama cult catches up (data/wanted.py). Drawn only while wanted.

EVENT = {
    "id": "ambush_cult",
    "title": "The Humming Outside",
    "description": (
        "AMBUSH. You wake at midnight to humming. Thirty hooded figures stand in a circle on your lawn, holding candles. In the middle, Bartholomew the sacred llama glares at your bedroom window.\n\n'The Llama remembers,' they chant. 'The Llama says you must make it up to him.'"
    ),
    "ambush": "cult",
    "no_tokens": True,
    "options": [
        {
            "label": "Do what they ask",
            "key": "do_the_penance",
            "description": "It involves a lot of hay and some light chanting.",
            "critical_success": "You do everything so well that Bartholomew forgives you and the cult offers you a hood of your own. You're no longer wanted.",
            "success": "You carry hay, chant, and apologise to the llama in front of everyone. You're forgiven and no longer wanted.",
            "mild_success": "It takes all night, but you finish. You're no longer wanted.",
            "mild_failure": "You're forgiven, but Bartholomew spits on you to seal it. You're no longer wanted.",
            "failure": "Saying sorry includes a 'donation'. A big one. You're no longer wanted, but you are poorer.",
            "critical_failure": "Making it up to him takes three days and costs a fortune. You're no longer wanted. You may be in the cult now, a bit.",
            "difficulty": "easy",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "health": "-S"},
            "failure_effects": {"money": "-M"},
            "sets": {"flags": ["-wanted_cult"], "rep": {"cult": "+2"}},
            "failure_sets": {"flags": ["-wanted_cult"], "rep": {"cult": "+1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "faction_cult_ritual", "option": "volunteer"}]
                    },
                    "success": "They remember you from the last ceremony and are more hurt than angry. You carry hay, say sorry to the llama, and you're no longer wanted.",
                },
            ],
            "critical_failure_effects": {"money": -190},
        },
        {
            "label": "Hum louder than them",
            "description": "Two can play at this game.",
            "critical_success": "Your hum is so deep and powerful that the cultists fall silent, bow and leave. They never come back.",
            "success": "You out-hum the lot of them. Shaken, they leave you in peace for good.",
            "mild_success": "It's a draw, but they're tired, and they agree to call it even. You're no longer wanted.",
            "mild_failure": "You lose your voice after ten minutes. They hum on, triumphant, until dawn.",
            "failure": "The neighbours call the police about the humming. Only you get in trouble.",
            "critical_failure": "You hum so hard you faint. You wake up wearing a small golden crown. Nobody will explain.",
            "checks": {"health": 1, "happiness": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": -15},
            "standing": {"failure": {"neighbours": "-1"}},
            "sets": {"flags": ["-wanted_cult"]},
        },
        {
            "label": "Offer Bartholomew a carrot",
            "description": "Skip them. Talk straight to the llama.",
            "critical_success": "Bartholomew eats the carrot and lies down at your feet. The cult has no choice: the Llama has spoken. You're no longer wanted.",
            "success": "Bartholomew accepts the carrot. The cult argues about it for an hour, then leaves. You're no longer wanted.",
            "mild_success": "Bartholomew takes the carrot and leaves with it. The cult follows, grumbling. It counts: you're no longer wanted.",
            "mild_failure": "Bartholomew spits the carrot back at you. The cult gasps.",
            "failure": "Bartholomew eats the carrot and your hand, briefly.",
            "critical_failure": "It's a parsnip. You can't tell the difference in the dark. Bartholomew is furious.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "sets": {"flags": ["-wanted_cult"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "wanted_sacred_llama", "option": "give_him_a_nice_scratch"}
                        ]
                    },
                    "success": "Bartholomew sniffs the carrot, then your scratching hand, and remembers. The cult argues for an hour, then leaves. You're no longer wanted.",
                    "failure": "Bartholomew remembers your scratching hand, takes the carrot and then takes the hand as well, briefly.",
                },
            ],
        },
        {
            "label": "Turn off the lights and go back to bed",
            "description": "If you can't see them, they aren't there.",
            "critical_success": "You sleep like a baby. In the morning they're gone and someone has weeded your garden.",
            "success": "You put in earplugs and sleep. They'll be back, but tonight you rest.",
            "mild_success": "You get a few hours. The humming gets into your dreams. They'll be back.",
            "mild_failure": "You can't sleep for the humming. You lie there until dawn.",
            "failure": "They hum all night. You go to work with dark circles round your eyes.",
            "critical_failure": "They come back every night for a week. You start humming in your sleep.",
            "performance_lost": {"failure": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["signed_rockstar"],
                    },
                    "mild_failure": "Your fans have found the cultists, and they're humming your single together under the window until dawn.",
                },
                {
                    "conditions": {"flags": ["-has_job"]},
                    "failure": "They hum all night. You get up with dark circles round your eyes.",
                },
            ],
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 20, "health": "-XS"},
        },
        {
            "label": "Remind them you're High Acolyte",
            "key": "pull_rank_as_high_acolyte",
            "description": "You still have the hood somewhere.",
            "critical_success": "You step out in the hood and thirty cultists drop to their knees. Bartholomew pretends he was only passing.",
            "success": "One look at the hood and they shuffle about, apologise and go home. You're no longer wanted.",
            "mild_success": "They check their list, find your name and agree, not happily, to call it even. You're no longer wanted.",
            "mild_failure": "The hood is on back to front. They let you off out of pity, which stings.",
            "failure": "They point out that even a High Acolyte must obey the llama.",
            "critical_failure": "The hood shrank in the wash. Nobody is impressed, least of all Bartholomew.",
            "conditions": {
                "happened": [{"event": "faction_high_acolyte"}],
                "not_happened": [
                    {
                        "event": "faction_high_acolyte",
                        "option": "hand_back_the_hood",
                        "outcome": "win",
                    }
                ],
            },
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["-wanted_cult"]},
        },
        {
            "label": "Let Pib get the door",
            "description": "He's been really wanting visitors.",
            "critical_failure": "Pib tells the cult where you keep everything, then offers to hold the llama while they look.",
            "failure": "Pib invites the cult in for tea and shows them your bedroom. They'll be back, and they know the way.",
            "mild_failure": "Pib puts the kettle on. The cult stays for three hours and leaves a note of what's still owing.",
            "mild_success": "Pib talks so long about his mum that the cult gives up, just to get away. You're no longer wanted.",
            "success": "Pib serves tea so dreadful that the cult signs anything to be excused from a second cup. You're no longer wanted.",
            "critical_success": "Pib and the cult get on very well and swap addresses. It was all a misunderstanding, apparently. You're no longer wanted.",
            "conditions": {
                "flags": ["demon_haunting"],
            },
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": ["-wanted_cult"],
            },
        },
        {
            "label": "Make a getaway in the car",
            "description": "Keys, coat, go. It won't stop them for long.",
            "critical_failure": "You reverse into the cult and then into your own gatepost.",
            "failure": "It won't start. The cult helpfully wait, then surround you.",
            "mild_failure": "You get to the end of the road and meet the cult coming the other way.",
            "mild_success": "You get away, the long way round, with the handbrake on.",
            "success": "You drive off round the corner while the cult are still looking for their glasses.",
            "critical_success": "A getaway so smooth that you stop for chips on the way. You've never felt so alive.",
            "conditions": {
                "flags": ["item_car"],
                "experiences": ["driving"],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "health": -15,
                "stress": "+M",
            },
        },
    ],
}
