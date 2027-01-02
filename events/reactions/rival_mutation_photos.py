# The rival finds out about the mutation and makes the most of it.

EVENT = {
    "id": "reaction_rival_mutation_photos",
    "reaction": "mutation",
    "followup_only": True,
    "conditions": {"cast": {"rival": "met"}},
    "title": "{rival} Has a Camera",
    "description": (
        "Someone took a photo of your new mutation. That someone was {rival}.\n\n"
        "It's now on every lamp post in town, captioned 'WOULD YOU TRUST THIS PERSON?'. "
        "It's had four hundred shares online."
    ),
    "options": [
        {
            "label": "Enjoy it: become a celebrity",
            "key": "lean_into_it_become_a_celebrity",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "reaction_rival_filmed_meltdown"}]},
                    "success": "The town has seen {rival}'s camera work before. This time you're ready, with a better photo and a better caption.",
                    "failure": "People say it's the meltdown one again. You're now a double act with {rival}, and you're not the popular half.",
                }
            ],
            "description": "If they want a mutant, they'll get a mutant.",
            "critical_success": "You do a photo shoot, a podcast and a ribbon-cutting at the garden centre. You're the town's favourite mutant. {rival} tears down their own posters in a rage.",
            "success": "You post a better photo, with a better caption. The internet is on your side. {rival} looks petty.",
            "mild_success": "Some people love it, some don't. At least it's your story now, not {rival}'s.",
            "mild_failure": "Your 'proud mutant' post gets fewer shares than the lamp post. {rival} reposts it with laughing faces.",
            "failure": "The internet decides you're a hoax. Somebody makes a meme. It's not a kind one.",
            "critical_failure": "A tabloid picks it up: 'LOCAL MUTANT IN FEUD'. {rival} is quoted as 'a concerned neighbour'.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "sets": {"cast": {"rival": "-1"}},
        },
        {
            "label": "Take the posters down, quietly",
            "description": "All of them. Before breakfast.",
            "critical_success": "You get every last poster before anyone's up, and you find {rival}'s receipt from the print shop. You frame it.",
            "success": "You get most of them. The rest are rained on by lunch. It blows over.",
            "mild_success": "You get the ones on your street. Other streets will have to cope.",
            "mild_failure": "Every poster you take down, {rival} puts up two. It's like fighting a paper monster that grows new heads.",
            "failure": "You're caught tearing down posters by a police officer, who thinks you're the vandal.",
            "critical_failure": "You fall off a ladder taking down the highest poster. {rival} takes a photo of that too.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "health": "-S"},
        },
        {
            "label": "Turn up at {rival}'s door, mutation first",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_rival_in_trouble",
                                "option": "help_them_nicely",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "{rival} opens the door, remembers the jump leads and goes red. The posters are gone by evening, with an apology.",
                    "failure": "{rival} says one jump start doesn't buy silence, and films the whole thing.",
                }
            ],
            "description": "Let them see it up close.",
            "critical_success": "{rival} opens the door, sees it moving, and slams it shut. Through the letterbox they agree to delete everything. They're actually terrified of you now.",
            "success": "{rival} goes pale. The posters are gone by evening, and so is their smirk.",
            "mild_success": "{rival} pretends not to be scared. Their hand is shaking. That'll do.",
            "mild_failure": "{rival} isn't in. Their mum is. She is not impressed and calls you rude.",
            "failure": "{rival} films the whole thing and posts it as 'MUTANT THREATENS LOCAL HERO'.",
            "critical_failure": "Your mutation chooses that moment to misbehave. {rival} films it. You have never been less frightening.",
            "checks": {"social": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"social": "-M"},
            "sets": {"cast": {"rival": "+2"}},
            "failure_sets": {"cast": {"rival": "-1"}},
        },
        {
            "label": "Get {friend} to post something nicer",
            "description": "Friends outrank lamp posts.",
            "critical_success": "{friend} posts a photo of you being lovely, mutation and all. It gets ten times the shares. People stop you in the street to say hello.",
            "success": "{friend}'s post does the trick. The lamp posts are bare by Friday.",
            "mild_success": "Only forty people see it, but they're the right forty.",
            "mild_failure": "{friend} picks a photo of you asleep, mouth open.",
            "failure": "{friend} gets into a row in the comments that lasts all week.",
            "critical_failure": "{friend}'s post explains the mutation in more detail than anyone needed.",
            "conditions": {"flags": ["best_friend"]},
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
